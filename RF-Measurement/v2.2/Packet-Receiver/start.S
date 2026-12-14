.section .init,"ax",@progbits
.global _start
_start:
    la sp, _stack_top
    tail receive_forever
