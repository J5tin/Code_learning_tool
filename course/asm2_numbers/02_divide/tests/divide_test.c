#include "check.h"

long minutes_in(long seconds);
long seconds_left(long seconds);

int main(void) {
  /* The third argument leaves something in rdx on purpose. */
  same("minutes_in(200)", CALL(minutes_in, 200, 0, 1), 3);
  same("seconds_left(200)", CALL(seconds_left, 200, 0, 1), 20);
  same("minutes_in(59)", CALL(minutes_in, 59, 0, 1), 0);
  same("seconds_left(3600)", CALL(seconds_left, 3600, 0, 1), 0);
  same("minutes_in(-61)", CALL(minutes_in, -61, 0, 1), -1);
  same("seconds_left(-61)", CALL(seconds_left, -61, 0, 1), -1);
  return done();
}
