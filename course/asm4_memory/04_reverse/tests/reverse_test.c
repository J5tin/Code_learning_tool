#include "check.h"

void reverse(char *text, long length);

static void try(const char *what, const char *text, const char *expected) {
  char copy[32] = "[";
  strcat(copy, text);
  strcat(copy, "]");
  CALL(reverse, copy + 1, strlen(text));
  same_text(what, copy, expected);
}

int main(void) {
  try("an even length", "stop", "[pots]");
  try("an odd length", "live!", "[!evil]");
  try("one letter", "x", "[x]");
  try("nothing at all", "", "[]");
  return done();
}
