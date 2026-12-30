        .intel_syntax noprefix
        .globl  steps
steps:
        xor     eax, eax
.Lnext:
        cmp     rdi, 1
        je      .Ldone
        inc     rax
        test    rdi, 1
        jnz     .Lodd
        shr     rdi, 1
        jmp     .Lnext
.Lodd:
        lea     rdi, [rdi + rdi * 2 + 1]
        jmp     .Lnext
.Ldone:
        ret
