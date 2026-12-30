#include "check.h"

void apply(long *numbers, long count, long (*fn)(long));

static int misaligned;

/* Squares x, spoils every register it may, and looks at the stack. */
__attribute__((naked)) static long square(long x) {
  __asm__(
      "lea rax, [rsp + 8]\n"
      "and eax, 15\n"
      "or misaligned[rip], eax\n"
      "mov rax, rdi\n"
      "imul rax, rdi\n"
      "mov rcx, 1\n" "mov rdx, 1\n" "mov rsi, 1\n" "mov rdi, 1\n"
      "mov r8, 1\n" "mov r9, 1\n" "mov r10, 1\n" "mov r11, 1\n"
      "ret\n");
}

static long negate(long x) {
  return -x;
}

int main(void) {
  long numbers[] = {2, -3, 10, 7};
  CALL(apply, numbers, 3, square);
  same("the first became 4", numbers[0], 4);
  same("the second became 9", numbers[1], 9);
  same("the third became 100", numbers[2], 100);
  same("the fourth was left alone", numbers[3], 7);
  CALL(apply, numbers, 4, negate);
  same("another function", numbers[3], -7);
  CALL(apply, numbers, 0, negate);
  same("rsp was a multiple of 16 before each call", misaligned == 0, 1);
  same("a count of 0", numbers[0], -4);
  return done();
}
