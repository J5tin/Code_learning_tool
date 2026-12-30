        .intel_syntax noprefix
        .globl  _start

        .data
msg:    .asciz  "found it\n"

        .text
_start:
        mov     rbx, msg[rip]
        xor     edx, edx
.Lcount:
        cmp     byte ptr [rbx + rdx], 0
        je      .Lprint
        inc     rdx
        jmp     .Lcount
.Lprint:
        mov     rax, 1
        mov     rdi, 1
        mov     rsi, rbx
        syscall

        mov     rax, 60
        xor     edi, edi
        syscall
