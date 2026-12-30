        .intel_syntax noprefix
        .globl  a, b, c
a:
        lea     rax, [rdi + rdi * 4]
        add     rax, rax
        ret
b:
        mov     rax, rdi
        cmp     rsi, rdi
        cmovl   rax, rsi
        ret
c:
        xor     eax, eax
        test    rdi, rdi
        je      .L2
.L1:
        mov     rdx, rdi
        and     edx, 1
        add     rax, rdx
        shr     rdi, 1
        jne     .L1
.L2:
        ret
