        .intel_syntax noprefix
        .globl  _start
_start:
        mov     rax, 42         # system call 60: exit
        mov     rdi, 60         # its argument: the exit code
        syscall
