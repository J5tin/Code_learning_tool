#include "check.h"

long length_of(const char *text);

int main(void) {
  same("\"kopi\"", CALL(length_of, "kopi"), 4);
  same("\"\"", CALL(length_of, ""), 0);
  same("\"a\", with more after it", CALL(length_of, "a\0bcdefgh"), 1);
  same("a longer one", CALL(length_of, "assembly is fun"), 15);
  return done();
}
