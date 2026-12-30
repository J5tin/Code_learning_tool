#include <stdio.h>

int less(void), below(void), above(void), zero(void), after_sub(void);

int main(void) {
  printf("less %d\n", less());
  printf("below %d\n", below());
  printf("above %d\n", above());
  printf("zero %d\n", zero());
  printf("after_sub %d\n", after_sub());
}
