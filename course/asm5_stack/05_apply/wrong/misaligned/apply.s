        .intel_syntax noprefix
        .globl  apply
apply:
        push    rbx
        push    r12
        push    r13
        push    r13
        mov     rbx, rdi
        mov     r12, rsi
        mov     r13, rdx
.Lnext:
        test    r12, r12
        jle     .Ldone
        mov     rdi, [rbx]
        call    r13
        mov     [rbx], rax
        add     rbx, 8
        dec     r12
        jmp     .Lnext
.Ldone:
        pop     r13
        pop     r13
        pop     r12
        pop     rbx
        ret
