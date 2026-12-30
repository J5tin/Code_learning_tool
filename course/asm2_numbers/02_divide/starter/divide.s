        .intel_syntax noprefix
        .globl  minutes_in, seconds_left
minutes_in:
        mov     rax, rdi
        ret

seconds_left:
        mov     rax, rdi
        ret
