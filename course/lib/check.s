# watched_call(fn, a, b, c, d, e, f): call fn(a, ..., f) and notice whether it
# changed a register that belongs to its caller.
        .intel_syntax noprefix
        .globl  watched_call, registers_changed
        .bss
        .balign 8
registers_changed:
        .zero   8
        .text
watched_call:
        push    rbx
        push    rbp
        push    r12
        push    r13
        push    r14
        push    r15
        mov     rax, rdi
        mov     rdi, rsi
        mov     rsi, rdx
        mov     rdx, rcx
        mov     rcx, r8
        mov     r8, r9
        mov     r9, [rsp + 56]
        sub     rsp, 8
        mov     rbx, 0x1111
        mov     rbp, 0x2222
        mov     r12, 0x3333
        mov     r13, 0x4444
        mov     r14, 0x5555
        mov     r15, 0x6666
        call    rax
        xor     rbx, 0x1111
        xor     rbp, 0x2222
        xor     r12, 0x3333
        xor     r13, 0x4444
        xor     r14, 0x5555
        xor     r15, 0x6666
        or      rbx, rbp
        or      rbx, r12
        or      rbx, r13
        or      rbx, r14
        or      rbx, r15
        or      registers_changed[rip], rbx
        add     rsp, 8
        pop     r15
        pop     r14
        pop     r13
        pop     r12
        pop     rbp
        pop     rbx
        ret
