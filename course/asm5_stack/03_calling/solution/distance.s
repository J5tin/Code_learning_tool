        .intel_syntax noprefix
        .globl  distance
distance:
        push    rbx
        sub     rdx, rcx
        mov     rbx, rdx
        sub     rdi, rsi
        call    size
        mov     rdi, rbx
        mov     rbx, rax
        call    size
        add     rax, rbx
        pop     rbx
        ret
