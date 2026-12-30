        .intel_syntax noprefix
        .globl  _start
_start:
        mov     rax, 60         # system call 60: exit
        mov     rdi, 42         # its argument: the exit code
        syscall
