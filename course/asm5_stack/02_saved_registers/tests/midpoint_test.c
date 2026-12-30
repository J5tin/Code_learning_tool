#include "check.h"

long midpoint(long a, long b, long c);

int main(void) {
  same("midpoint(3, 6, 9)", CALL(midpoint, 3, 6, 9), 6);
  same("midpoint(-3, 0, 0)", CALL(midpoint, -3, 0, 0), -1);
  return done();
}
