#include <stdio.h>

long a(long), b(long, long), c(long);

int main(void) {
  printf("a %ld\n", a(6));
  printf("b %ld %ld\n", b(3, 8), b(8, 3));
  printf("c %ld %ld\n", c(7), c(40));
}
