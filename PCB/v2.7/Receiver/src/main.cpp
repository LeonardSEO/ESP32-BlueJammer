// Vepando v2.7 | passive counter for the owner's VEP22 test packets.
#include <Arduino.h>
#include <SPI.h>
#include "display.h"

namespace {
constexpr int modePin = 26, userPin = 25, ledPin = 27;
constexpr uint8_t address[] = {'V', 'E', 'P', '2', '2'};
constexpr uint8_t config = 0, autoAck = 1, pipeEnable = 2, addressWidth = 3,
                  channel = 5, rfSetup = 6, status = 7, pipe0Address = 10,
                  pipe0Width = 17, fifoStatus = 23;
struct Frame {
    uint32_t magic, run, sequence, check;
};
static_assert(sizeof(Frame) == 16, "VEP22 frame layout");

struct Receiver {
    SPIClass bus;
    const int ce, cs, sck, mosi, miso;
    uint8_t frequency = 0;
    uint32_t count = 0;
    Receiver(uint8_t port, int enable, int select, int clock, int out, int in)
        : bus(port), ce(enable), cs(select), sck(clock), mosi(out), miso(in) {}

    void begin() {
        pinMode(ce, OUTPUT);
        digitalWrite(ce, LOW);
        pinMode(cs, OUTPUT);
        digitalWrite(cs, HIGH);
        bus.begin(sck, miso, mosi, cs);
    }
    void command(uint8_t op, const uint8_t *data, uint8_t *result, size_t length) {
        bus.beginTransaction(SPISettings(4000000, MSBFIRST, SPI_MODE0));
        digitalWrite(cs, LOW);
        bus.transfer(op);
        for (size_t i = 0; i < length; ++i) {
            uint8_t value = bus.transfer(data ? data[i] : 0xff);
            if (result) result[i] = value;
        }
        digitalWrite(cs, HIGH);
        bus.endTransaction();
    }
    void set(uint8_t reg, uint8_t value) { command(0x20 | reg, &value, nullptr, 1); }
    uint8_t get(uint8_t reg) {
        uint8_t value;
        command(reg, nullptr, &value, 1);
        return value;
    }
    bool ready() {
        return get(config) == 0x0f && get(autoAck) == 0 && get(channel) == frequency
            && get(pipeEnable) == 1 && get(pipe0Width) == sizeof(Frame);
    }
    bool prepare(uint8_t ch) {
        frequency = ch;
        set(config, 0x0d); // PRIM_RX with two-byte CRC, powered down
        set(autoAck, 0);
        set(pipeEnable, 1);
        set(addressWidth, 3);
        set(channel, ch);
        set(rfSetup, 0); // 1 Mbit/s
        command(0x20 | pipe0Address, address, nullptr, sizeof address);
        set(pipe0Width, sizeof(Frame));
        command(0xe2, nullptr, nullptr, 0); // flush RX
        set(status, 0x70);
        set(config, 0x0f);
        uint8_t actual[sizeof address];
        command(pipe0Address, nullptr, actual, sizeof actual);
        return ready() && !memcmp(address, actual, sizeof address) &&
               get(addressWidth) == 3 && (get(rfSetup) & 0x28) == 0;
    }
    bool poll() {
        if (get(fifoStatus) & 1) return false;
        Frame f;
        command(0x61, nullptr, reinterpret_cast<uint8_t*>(&f), sizeof f);
        set(status, 0x40);
        if (f.magic != 0x56455032UL || (f.sequence ^ f.check) != 0xa5a5a5a5UL) return false;
        ++count;
        return true;
    }
};
Receiver a(HSPI, 16, 15, 14, 13, 12), b(VSPI, 22, 21, 18, 23, 19);
CounterDisplay display;
bool split;
void stopReceivers() {
    digitalWrite(a.ce, LOW);
    digitalWrite(b.ce, LOW);
}
void fault() {
    stopReceivers();
    Serial.println("RX check failed. Power off and check both modules.");
    for (;;) {
        digitalWrite(ledPin, HIGH);
        delay(300);
        digitalWrite(ledPin, LOW);
        delay(300);
    }
}
void startReceivers(bool different) {
    stopReceivers();
    split = different;
    if (!a.prepare(76) || !b.prepare(split ? 40 : 76)) fault();
    delay(5);
    a.count = b.count = 0;
    digitalWrite(a.ce, HIGH);
    digitalWrite(b.ce, HIGH);
    Serial.printf("RX only | A CH76 | B CH%u\n", b.frequency);
}
}
void setup() {
    Serial.begin(115200);
    pinMode(modePin, INPUT_PULLUP);
    pinMode(userPin, INPUT_PULLUP);
    pinMode(ledPin, OUTPUT);
    a.begin();
    b.begin();
    display.begin();
    delay(110);
    startReceivers(digitalRead(modePin) == HIGH);
}
void loop() {
    static uint32_t lastReport = 0, changed = 0;
    static int sample = -1, stable = -1;
    static bool activity = false;
    const uint32_t now = millis();
    const int current = digitalRead(modePin) * 2 + digitalRead(userPin);
    if (sample != current) { sample = current; changed = now; }
    if (stable != sample && now - changed >= 35) {
        stable = sample;
        if ((stable >= 2) != split || !(stable & 1)) startReceivers(stable >= 2);
    }
    const bool gotA = a.poll(), gotB = b.poll();
    activity |= gotA || gotB;
    if (now - lastReport >= 500) {
        lastReport = now;
        if (!a.ready() || !b.ready()) fault();
        digitalWrite(ledPin, activity);
        activity = false;
        Serial.printf("%lu ms | CH%u A=%lu | CH%u B=%lu\n",
                      (unsigned long)now, a.frequency, (unsigned long)a.count,
                      b.frequency, (unsigned long)b.count);
        display.update(a.count, b.count);
    }
    delay(1);
}
