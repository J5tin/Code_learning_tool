        .intel_syntax noprefix
        .globl  minutes_in, seconds_left
minutes_in:
        mov     rax, rdi
        nop
        mov     rcx, 60
        idiv    rcx
        ret

seconds_left:
        mov     rax, rdi
        cqo
        mov     rcx, 60
        idiv    rcx
        mov     rax, rdx
        ret
