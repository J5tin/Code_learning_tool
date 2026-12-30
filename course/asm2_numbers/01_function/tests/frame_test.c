#include "check.h"

long frame(long width, long height, long border);

int main(void) {
  same("frame(10, 20, 0)", CALL(frame, 10, 20, 0), 200);
  same("frame(10, 20, 1)", CALL(frame, 10, 20, 1), 264);
  same("a very wide picture", CALL(frame, 5000000000, 2, 0), 10000000000);
  same("frame(3, 5, 4)", CALL(frame, 3, 5, 4), 143);
  return done();
}
