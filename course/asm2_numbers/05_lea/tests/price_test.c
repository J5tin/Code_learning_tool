#include "check.h"

long price(long cups);

int main(void) {
  same("price(0)", CALL(price, 0), 2);
  same("price(1)", CALL(price, 1), 11);
  same("price(100)", CALL(price, 100), 902);
  return done();
}
