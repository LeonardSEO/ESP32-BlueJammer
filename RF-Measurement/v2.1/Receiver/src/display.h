#pragma once
#include <Wire.h>

// SSD1306 in page-addressing mode. Refresh just the two counter rows.
class CounterDisplay {
    uint8_t address = 0;

    bool send(uint8_t kind, const uint8_t *bytes, size_t count) {
        Wire.beginTransmission(address);
        Wire.write(kind);
        Wire.write(bytes, count);
        return Wire.endTransmission() == 0;
    }

    bool row(uint8_t page, const uint8_t *pixels, size_t width) {
        const uint8_t cursor[] = {uint8_t(0xB0 + page), 0x00, 0x10};
        if (!send(0, cursor, sizeof(cursor))) return false;
        while (width) {
            size_t n = width > 16 ? 16 : width;
            if (!send(0x40, pixels, n)) return false;
            pixels += n;
            width -= n;
        }
        return true;
    }

    bool counter(uint8_t page, char label, uint32_t count) {
        static const uint8_t digits[][5] = {
            {62,81,73,69,62},{0,66,127,64,0},{66,97,81,73,70},{33,65,69,75,49},
            {24,20,18,127,16},{39,69,69,69,57},{60,74,73,73,48},{1,113,9,5,3},
            {54,73,73,73,54},{6,73,73,41,30},{126,17,17,17,126},{127,73,73,73,54}
        };
        char number[11];
        snprintf(number, sizeof(number), "%lu", (unsigned long)count);
        uint8_t pixels[72]{};
        memcpy(pixels, digits[label == 'A' ? 10 : 11], 5);
        for (size_t i = 0; number[i]; ++i) memcpy(pixels + 12 + i * 6, digits[number[i]-'0'], 5);
        return row(page, pixels, sizeof(pixels));
    }

public:
    void begin() {
        Wire.begin(4, 5, 400000);
        Wire.setTimeOut(10);
        for (uint8_t candidate : {0x3C, 0x3D}) {
            Wire.beginTransmission(candidate);
            if (Wire.endTransmission() == 0) { address = candidate; break; }
        }
        if (!address) return;
        const uint8_t setup[] = {0xAE,0xD5,0x80,0xA8,63,0xD3,0,0x40,0x8D,0x14,0x20,2,
                                 0xA1,0xC8,0xDA,0x12,0x81,0x7F,0xD9,0xF1,0xDB,0x40,0xA4,0xA6};
        bool ok = send(0, setup, sizeof(setup));
        uint8_t blank[128]{};
        for (uint8_t p = 0; ok && p < 8; ++p) ok = row(p, blank, sizeof(blank));
        const uint8_t on = 0xAF;
        if (!ok || !send(0, &on, 1)) address = 0;
    }

    void update(uint32_t a, uint32_t b) {
        if (address && (!counter(2, 'A', a) || !counter(5, 'B', b))) address = 0;
    }
};
