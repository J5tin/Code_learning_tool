        .intel_syntax noprefix
        .globl  swap, under, depth, changed
swap:
        mov     rax, 70
        mov     rcx, 5
        push    rax
        push    rcx
        pop     rax
        pop     rcx
        sub     rax, rcx
        ret
under:
        push    11
        push    22
        push    33
        mov     rax, [rsp + 8]
        add     rsp, 24
        ret
depth:
        mov     rax, rsp
        push    1
        push    2
        sub     rax, rsp
        pop     rcx
        pop     rcx
        ret
changed:
        mov     rcx, 6
        push    rcx
        add     rcx, 100
        add     qword ptr [rsp], 1
        pop     rax
        ret
