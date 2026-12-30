        .intel_syntax noprefix
        .globl  _start

        .data
digit:  .ascii  "?\n"

        .text
_start:
        mov     rbx, 5
.Lnext:
        mov     rcx, rbx
        add     cl, '0'
        mov     byte ptr digit[rip], cl
        mov     rax, 1
        mov     rdi, 1
        lea     rsi, digit[rip]
        mov     rdx, 2
        syscall
        dec     rbx
        jnz     .Lnext

        mov     rax, 60
        mov     rdi, 0
        syscall
