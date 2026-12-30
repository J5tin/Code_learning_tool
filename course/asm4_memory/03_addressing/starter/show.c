#include <stdio.h>

long first(void), second(void), low(void), next(void), gap(void);

int main(void) {
  printf("first %ld\n", first());
  printf("second %ld\n", second());
  printf("low %ld\n", low());
  printf("next %ld\n", next());
  printf("gap %ld\n", gap());
}
