#include "check.h"

long fact(long n);

int main(void) {
  same("fact(1)", CALL(fact, 1), 1);
  same("fact(0)", CALL(fact, 0), 1);
  same("fact(-7)", CALL(fact, -7), 1);
  same("fact(3)", CALL(fact, 3), 6);
  same("fact(10)", CALL(fact, 10), 3628800);
  return done();
}
