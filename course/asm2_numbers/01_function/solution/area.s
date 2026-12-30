        .intel_syntax noprefix
        .globl  frame
frame:
        add     rdx, rdx
        add     rdi, rdx
        add     rsi, rdx
        mov     rax, rdi
        imul    rax, rsi
        ret
