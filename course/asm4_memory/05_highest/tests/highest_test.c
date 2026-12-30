#include "check.h"

long highest(int *temperatures, long count);

int main(void) {
  int week[] = {31, 28, 33, 33, 30};
  int cold[] = {-9, -3, -7};
  int mixed[] = {2, -5};
  same("the first of two equal", CALL(highest, week, 5), 2);
  same("all below zero", CALL(highest, cold, 3), 1);
  same("mixed signs", CALL(highest, mixed, 2), 0);
  int rising[] = {1, 2, 9};
  same("the last one", CALL(highest, rising, 3), 2);
  same("only one", CALL(highest, cold, 1), 0);
  return done();
}
