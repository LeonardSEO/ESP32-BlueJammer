#include <Arduino.h>
#include <driver/uart.h>
#include <cstring>
#include "display.h"

// The carrier only connects the modem's output to each ESP32 input.
struct Input {
    uart_port_t port;
    int pin;
    char label;
    uint8_t bytes[16]{};
    size_t used = 0;
    uint32_t decoded = 0;
    QueueHandle_t events = nullptr;

    Input(uart_port_t port, int pin, char label) : port(port), pin(pin), label(label) {}

    void begin() {
        uart_config_t config{};
        config.baud_rate = 9600;
        config.data_bits = UART_DATA_8_BITS;
        config.parity = UART_PARITY_DISABLE;
        config.stop_bits = UART_STOP_BITS_1;
        config.flow_ctrl = UART_HW_FLOWCTRL_DISABLE;
        config.source_clk = UART_SCLK_APB;
        ESP_ERROR_CHECK(uart_param_config(port, &config));
        ESP_ERROR_CHECK(uart_set_pin(port, UART_PIN_NO_CHANGE, pin, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
        ESP_ERROR_CHECK(uart_driver_install(port, 2048, 0, 64, &events, 0));
    }

    void poll() {
        uart_event_t event;
        while (xQueueReceive(events, &event, 0)) {
            if (event.type == UART_FIFO_OVF || event.type == UART_BUFFER_FULL ||
                event.type == UART_FRAME_ERR || event.type == UART_PARITY_ERR) {
                Serial.printf("ERROR,%c,%d\n", label, int(event.type));
                used = 0;
            }
        }
        uint8_t chunk[64];
        int count = uart_read_bytes(port, chunk, sizeof(chunk), 0);
        for (int i = 0; i < count; ++i) {
            bytes[used++] = chunk[i];
            if (used < sizeof(bytes)) continue;
            uint32_t words[4];
            memcpy(words, bytes, sizeof(words)); // ESP32 and wire format are little-endian.
            if (words[0] == 0x56455032 && (words[2] ^ 0xA5A5A5A5u) == words[3]) {
                ++decoded;
                Serial.printf("%c,%lu,%lu,%lu\n", label, (unsigned long)words[1],
                              (unsigned long)words[2], (unsigned long)millis());
                used = 0;
            } else {
                memmove(bytes, bytes + 1, sizeof(bytes) - 1);
                --used;
            }
        }
    }
};

Input radioA(UART_NUM_1, 34, 'A');
Input radioB(UART_NUM_2, 35, 'B');

CounterDisplay display;

void setup() {
    Serial.begin(115200);
    radioA.begin();
    radioB.begin();
    display.begin();
    Serial.println("READY");
}

void loop() {
    radioA.poll();
    radioB.poll();
    static uint32_t refreshed = 0;
    if (millis() - refreshed >= 500) {
        refreshed = millis();
        display.update(radioA.decoded, radioB.decoded);
    }
    delay(1);
}
