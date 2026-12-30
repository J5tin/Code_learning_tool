        .intel_syntax noprefix
        .globl  apply
apply:
        push    rbx
        push    r12
        push    r13
        mov     rbx, rdi
        nop
        mov     r13, rdx
.Lnext:
        test    rsi, rsi
        jle     .Ldone
        mov     rdi, [rbx]
        call    r13
        mov     [rbx], rax
        add     rbx, 8
        dec     rsi
        jmp     .Lnext
.Ldone:
        pop     r13
        pop     r12
        pop     rbx
        ret
