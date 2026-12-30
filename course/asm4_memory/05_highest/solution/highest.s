        .intel_syntax noprefix
        .globl  highest
highest:
        xor     eax, eax
        mov     edx, [rdi]
        mov     ecx, 1
.Lnext:
        cmp     rcx, rsi
        jge     .Ldone
        mov     r8d, [rdi + rcx * 4]
        cmp     r8d, edx
        jle     .Lskip
        mov     edx, r8d
        mov     rax, rcx
.Lskip:
        inc     rcx
        jmp     .Lnext
.Ldone:
        ret
