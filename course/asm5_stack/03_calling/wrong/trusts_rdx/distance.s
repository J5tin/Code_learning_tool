        .intel_syntax noprefix
        .globl  distance
distance:
        push    rbx
        sub     rdi, rsi
        call    size
        sub     rdx, rcx
        mov     rdi, rdx
        mov     rbx, rax
        call    size
        add     rax, rbx
        pop     rbx
        ret
