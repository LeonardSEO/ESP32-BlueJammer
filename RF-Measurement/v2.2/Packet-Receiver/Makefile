CROSS ?= riscv-none-elf-
CFLAGS = -march=rv32ec -mabi=ilp32e -Os -ffreestanding -fno-builtin -msmall-data-limit=0 -Wall -Wextra -Werror
receiver.bin: receiver.elf
	$(CROSS)objcopy -O binary $< $@
receiver.elf: start.S receiver.c receiver.ld
	$(CROSS)gcc $(CFLAGS) -nostdlib -Wl,--no-relax,--build-id=none,-T,receiver.ld start.S receiver.c -o $@
