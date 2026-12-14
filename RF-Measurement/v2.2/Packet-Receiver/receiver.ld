ENTRY(_start)
MEMORY {
    flash (rx) : ORIGIN = 0x00000000, LENGTH = 16K
    ram (rw) : ORIGIN = 0x20000000, LENGTH = 2K
}
_stack_top = ORIGIN(ram) + LENGTH(ram);
SECTIONS {
    .text : { KEEP(*(.init)) *(.text*) *(.rodata*) } > flash
    .data : { *(.data*) *(.sdata*) } > ram
    .bss : { *(.bss*) *(.sbss*) *(COMMON) } > ram
    ASSERT(SIZEOF(.data) == 0 && SIZEOF(.bss) == 0, "Startup requires stateless globals")
}
