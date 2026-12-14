/* CH32V003F4P6, reset clock 24 MHz. Independent fixed-address packet receiver. */
#include <stdint.h>

#define REG32(addr) (*(volatile uint32_t *)(addr))
#define REG16(addr) (*(volatile uint16_t *)(addr))
#define APB2_CLOCK REG32(0x40021018)
#define PORTC_CONFIG REG32(0x40011000)
#define PORTC_INPUT REG32(0x40011008)
#define PORTC_SET_RESET REG32(0x40011010)
#define PORTD_CONFIG REG32(0x40011400)
#define UART_STATUS REG16(0x40013800)
#define UART_DATA REG16(0x40013804)
#define UART_DIVISOR REG16(0x40013808)
#define UART_CONTROL REG16(0x4001380c)

enum { CSN = 1, CE = 3, SCK = 5, MOSI = 6, MISO = 7 };
enum { CONFIG = 0, EN_AA = 1, EN_RXADDR = 2, SETUP_AW = 3, RF_CH = 5,
       RF_SETUP = 6, STATUS = 7, RX_ADDR_P0 = 10, RX_PW_P0 = 17, FIFO_STATUS = 23 };
enum { PACKET_BYTES = 16, CHANNEL = 76 };

static void pin(unsigned port_bit, unsigned high) {
    PORTC_SET_RESET = 1u << (high ? port_bit : port_bit + 16);
}

static uint8_t shift(uint8_t byte) {
    uint8_t received = 0;
    for (unsigned i = 0; i < 8; ++i) {
        pin(MOSI, byte & 0x80);
        pin(SCK, 1);
        received = (received << 1) | ((PORTC_INPUT >> MISO) & 1);
        pin(SCK, 0);
        byte <<= 1;
    }
    return received;
}

static void write_register(uint8_t reg, uint8_t value) {
    pin(CSN, 0);
    shift(0x20 | reg);
    shift(value);
    pin(CSN, 1);
}

static uint8_t read_register(uint8_t reg) {
    pin(CSN, 0);
    shift(reg);
    uint8_t result = shift(0xff);
    pin(CSN, 1);
    return result;
}

static void settle(void) {
    /* At 24 MHz, 3 million volatile loop iterations exceed 125 ms. */
    for (volatile unsigned i = 0; i < 3000000; ++i) {}
}

static void start_receiver(void) {
    static const uint8_t address[] = {'V', 'E', 'P', '2', '2'};
    pin(CE, 0);
    write_register(CONFIG, 0x0d); /* PRIM_RX, 16-bit CRC, powered down. */
    write_register(EN_AA, 0);    /* No acknowledgement transmissions. */
    write_register(EN_RXADDR, 1);
    write_register(SETUP_AW, 3);
    write_register(RF_CH, CHANNEL);
    write_register(RF_SETUP, 0); /* 1 Mbit/s. */
    pin(CSN, 0);
    shift(0x20 | RX_ADDR_P0);
    for (unsigned i = 0; i < sizeof address; ++i) shift(address[i]);
    pin(CSN, 1);
    write_register(RX_PW_P0, PACKET_BYTES);
    pin(CSN, 0);
    shift(0xe2); /* Flush stale RX FIFO after a controller-only reset. */
    pin(CSN, 1);
    write_register(STATUS, 0x70);
    write_register(CONFIG, 0x0f);
    settle();
    pin(CE, 1);
}

static uint32_t little_word(const uint8_t *p) {
    return p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}

void receive_forever(void) {
    APB2_CLOCK |= (1u << 14) | (1u << 5) | (1u << 4) | 1u;
    pin(CSN, 1);
    pin(CE, 0);
    pin(SCK, 0);
    pin(MOSI, 0);
    /* 2 MHz push-pull outputs on CSN, CE, SCK and MOSI; floating MISO input. */
    PORTC_CONFIG = 0x42242424;
    PORTD_CONFIG = (PORTD_CONFIG & ~(15u << 20)) | (10u << 20); /* PD5 USART TX */
    UART_DIVISOR = 2500; /* 24 MHz / 9600 */
    UART_CONTROL = (1u << 13) | (1u << 3);
    settle();
    for (;;) {
        start_receiver();
        while (read_register(CONFIG) == 0x0f && read_register(RF_CH) == CHANNEL) {
            if (read_register(FIFO_STATUS) & 1) continue;
            uint8_t packet[PACKET_BYTES];
            pin(CSN, 0);
            shift(0x61); /* R_RX_PAYLOAD */
            for (unsigned i = 0; i < sizeof packet; ++i) packet[i] = shift(0xff);
            pin(CSN, 1);
            write_register(STATUS, 0x40);
            if (little_word(packet) != 0x56455032u ||
                (little_word(packet + 8) ^ little_word(packet + 12)) != 0xa5a5a5a5u) continue;
            for (unsigned i = 0; i < sizeof packet; ++i) {
                while (!(UART_STATUS & 0x80)) {}
                UART_DATA = packet[i];
            }
        }
        pin(CE, 0);
        settle();
    }
}
