        .intel_syntax noprefix
        .globl  midpoint
midpoint:
        push    rbx
        push    r12
        mov     rbx, rdi
        add     rbx, rsi
        add     rbx, rdx
        mov     r12, 3
        mov     rax, rbx
        cqo
        idiv    r12
        pop     r12
        pop     rbx
        ret
