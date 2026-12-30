#include "check.h"

long total(long *numbers, long count);

int main(void) {
  long numbers[] = {5, -2, 40, 7, 1000};
  same("the first 4", CALL(total, numbers, 4), 50);
  same("only the first", CALL(total, numbers, 1), 5);
  same("none", CALL(total, numbers, 0), 0);
  long large[] = {3000000000, 3000000000};
  same("a sum beyond 32 bits", CALL(total, large, 2), 6000000000);
  same("starting at the second", CALL(total, numbers + 1, 2), 38);
  return done();
}
