        .intel_syntax noprefix
        .globl  distance
distance:
        sub     rdi, rsi
        call    size
        ret
