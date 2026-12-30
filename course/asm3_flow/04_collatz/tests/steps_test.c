#include "check.h"

long steps(long n);

int main(void) {
  same("steps(1)", CALL(steps, 1), 0);
  same("steps(2)", CALL(steps, 2), 1);
  same("steps(6)", CALL(steps, 6), 8);
  same("steps(27)", CALL(steps, 27), 111);
  return done();
}
