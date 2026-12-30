#include "check.h"

char *to_text(long n, char *end);

static void try(long n, const char *expected) {
  char buffer[32];
  memset(buffer, '#', sizeof buffer);
  buffer[31] = 0;
  char *start = (char *) CALL(to_text, n, buffer + 31);
  if (start != buffer + 31 - strlen(expected)) {
    report("the address is where the first digit belongs", 0);
    return;
  }
  same_text(expected, start, expected);
  same("  and nothing in front of it", start[-1], '#');
  same("  and the end was left alone", buffer[31], 0);
}

int main(void) {
  try(7, "7");
  try(407, "407");
  try(0, "0");
  try(9000000000L, "9000000000");
  return done();
}
