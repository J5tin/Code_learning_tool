#include <stdio.h>

long swap(void), under(void), depth(void), changed(void);

int main(void) {
  printf("swap %ld\n", swap());
  printf("under %ld\n", under());
  printf("depth %ld\n", depth());
  printf("changed %ld\n", changed());
}
