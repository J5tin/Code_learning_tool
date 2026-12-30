        .intel_syntax noprefix
        .globl  one, two, three, four
one:
        mov     rax, 0x1234
        mov     al, 0xff
        ret
two:
        mov     rax, -1
        mov     ax, 0
        ret
three:
        mov     rax, -1
        mov     eax, 7
        ret
four:
        mov     rax, 0x10ff
        add     al, 1
        ret
