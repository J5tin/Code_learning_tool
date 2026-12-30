        .intel_syntax noprefix
        .globl  midpoint
midpoint:
        push    rbx
        mov     rbx, rdi
        add     rbx, rsi
        add     rbx, rdx
        mov     r12, 3
        mov     rax, rbx
        cqo
        idiv    r12
        pop     rbx
        ret
