        .intel_syntax noprefix
        .globl  _start

        .bss
buf:    .zero   4096

        .text
_start:
        xor     eax, eax        # read
        xor     edi, edi
        lea     rsi, buf[rip]
        mov     edx, 4096
        syscall
        test    rax, rax
        jle     .Lexit
        mov     rbx, rax        # how many bytes we got

        xor     ecx, ecx
.Lletter:
        cmp     byte ptr [rsi + rcx], 'a'
        jb      .Lskip
        cmp     byte ptr [rsi + rcx], 'z'
        jae      .Lskip
        sub     byte ptr [rsi + rcx], 32
.Lskip:
        inc     rcx
        cmp     rcx, rbx
        jb      .Lletter

        mov     eax, 1          # write
        mov     edi, 1
        mov     rdx, rbx
        syscall
        jmp     _start

.Lexit:
        mov     eax, 60
        xor     edi, edi
        syscall
