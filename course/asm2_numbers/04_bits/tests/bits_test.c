#include "check.h"

long is_on(long lamps, long n);
long toggle(long lamps, long n);

int main(void) {
  same("is_on(0b1010, 1)", CALL(is_on, 10, 1), 1);
  same("is_on(0b1010, 2)", CALL(is_on, 10, 2), 0);
  same("is_on(0b1010, 0)", CALL(is_on, 10, 0), 0);
  same("lamp 40 is on", CALL(is_on, 1L << 40, 40), 1);
  same("toggle(0b1010, 0)", CALL(toggle, 10, 0), 11);
  same("toggle(0b1010, 3)", CALL(toggle, 10, 3), 2);
  same("toggle(0, 40)", CALL(toggle, 0, 40), 1L << 40);
  return done();
}
