        .intel_syntax noprefix
        .globl  to_text
to_text:
        mov     rax, rdi
        mov     ecx, 10
.Lnext:
        test    rax, rax
        jz      .Lout
        xor     edx, edx
        div     rcx
        add     dl, '0'
        dec     rsi
        mov     [rsi], dl
        test    rax, rax
        jnz     .Lnext
.Lout:
        mov     rax, rsi
        ret
