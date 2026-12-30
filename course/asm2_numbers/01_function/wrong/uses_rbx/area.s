        .intel_syntax noprefix
        .globl  frame
frame:
        add     rdx, rdx
        add     rdi, rdx
        add     rsi, rdx
        mov     rbx, rdi
        mov     rax, rbx
        imul    rax, rsi
        ret
