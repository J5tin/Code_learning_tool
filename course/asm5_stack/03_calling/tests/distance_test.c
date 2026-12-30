#include "check.h"

long distance(long a, long b, long c, long d);

static int calls, misaligned;

/* The address of a local array shows whether the stack was a multiple of 16. */
__attribute__((naked)) long size(long x) {
  __asm__(
      "inc dword ptr calls[rip]\n"
      "lea rax, [rsp + 8]\n"
      "and eax, 15\n"
      "or misaligned[rip], eax\n"
      "mov rax, rdi\n"
      "neg rax\n"
      "cmovs rax, rdi\n"
      "mov rcx, -77\n" "mov rdx, -77\n" "mov rsi, -77\n" "mov rdi, -77\n"
      "mov r8, -77\n" "mov r9, -77\n" "mov r10, -77\n" "mov r11, -77\n"
      "ret\n");
}

int main(void) {
  same("distance(1, 5, 9, 2)", CALL(distance, 1, 5, 9, 2), 11);
  same("distance(5, 1, 2, 9)", CALL(distance, 5, 1, 2, 9), 11);
  same("distance(0, 0, -4, 4)", CALL(distance, 0, 0, -4, 4), 8);
  same("size was called twice each time", calls, 6);
  same("rsp was a multiple of 16 before each call", misaligned == 0, 1);
  return done();
}
