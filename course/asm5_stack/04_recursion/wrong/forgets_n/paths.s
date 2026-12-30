        .intel_syntax noprefix
        .globl  fact
fact:
        cmp     rdi, 1
        jle     .Lsimple
        push    rdi
        sub     qword ptr [rsp], 1
        dec     rdi
        call    fact
        pop     rdi
        imul    rax, rdi
        ret
.Lsimple:
        mov     eax, 1
        ret
