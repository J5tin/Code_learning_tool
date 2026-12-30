#include <stdio.h>

unsigned long one(void), two(void), three(void), four(void);

int main(void) {
  printf("one 0x%lx\n", one());
  printf("two 0x%lx\n", two());
  printf("three 0x%lx\n", three());
  printf("four 0x%lx\n", four());
}
