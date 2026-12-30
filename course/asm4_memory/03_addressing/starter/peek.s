        .intel_syntax noprefix
        .globl  first, second, low, next, gap

        .data
nums:   .quad   10, 20, 30, 40
pair:   .long   0x0102
last:   .byte   9

        .text
first:
        mov     rax, nums[rip + 8]
        ret
second:
        lea     rdx, nums[rip]
        mov     rcx, 2
        mov     rax, [rdx + rcx * 8]
        add     rax, [rdx]
        ret
low:
        movzx   eax, byte ptr pair[rip]
        ret
next:
        movzx   eax, byte ptr pair[rip + 1]
        ret
gap:
        lea     rax, last[rip]
        lea     rdx, nums[rip]
        sub     rax, rdx
        ret
