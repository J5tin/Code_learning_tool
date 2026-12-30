#include "check.h"

long larger(long a, long b);

int main(void) {
  same("larger(3, 9)", CALL(larger, 3, 9), 9);
  same("larger(9, 3)", CALL(larger, 9, 3), 9);
  same("larger(4, 4)", CALL(larger, 4, 4), 4);
  same("larger(-5, 2)", CALL(larger, -5, 2), 2);
  same("larger(-5, -9)", CALL(larger, -5, -9), -5);
  same("a number beyond 32 bits", CALL(larger, 1L << 32, 5), 1L << 32);
  return done();
}
