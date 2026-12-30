#include "check.h"

long blocks(long n);

int main(void) {
  same("blocks(1)", CALL(blocks, 1), 1);
  same("blocks(4)", CALL(blocks, 4), 10);
  same("blocks(1000)", CALL(blocks, 1000), 500500);
  same("blocks(100000)", CALL(blocks, 100000), 5000050000);
  same("blocks(0)", CALL(blocks, 0), 0);
  same("blocks(-3)", CALL(blocks, -3), 0);
  return done();
}
