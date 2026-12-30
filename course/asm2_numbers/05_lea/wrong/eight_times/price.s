        .intel_syntax noprefix
        .globl  price
price:
        lea     rax, [rdi * 8 + 2]
        ret
