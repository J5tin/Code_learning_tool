/* The small test helper behind the assembly exercises. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* In check.s: calls fn like a normal C call, but also watches the registers
   that a function must give back unchanged. */
extern long watched_call(void *fn, long a, long b, long c, long d, long e, long f);
extern long registers_changed;

static int passed, failed;

static void report(const char *what, int ok) {
  if (ok) {
    passed++;
    printf("ok    %s\n", what);
  } else {
    failed++;
    printf("WRONG %s\n", what);
  }
}

static inline void same(const char *what, long got, long expected) {
  report(what, got == expected);
  if (got != expected) {
    printf("        expected: %ld\n        got:      %ld\n", expected, got);
  }
}

static inline void same_text(const char *what, const char *got, const char *expected) {
  report(what, strcmp(got, expected) == 0);
  if (strcmp(got, expected) != 0) {
    printf("        expected: \"%s\"\n        got:      \"%.60s\"\n", expected, got);
  }
}

static inline int done(void) {
  report("rbx, rbp and r12 to r15 are as they were", !registers_changed);
  if (failed) {
    printf("%d of %d checks failed.\n", failed, passed + failed);
    return 1;
  }
  printf("All %d checks passed.\n", passed);
  return 0;
}

/* Arguments that a call leaves out hold leftovers, as they would in real life. */
#define CALL(fn, ...) CALL_(fn, __VA_ARGS__ __VA_OPT__(,) \
  0x5eed00000007, 0x5eed0000000b, 0x5eed0000000d, 0x5eed00000011, 0x5eed00000013, 0x5eed00000017)
#define CALL_(fn, a, b, c, d, e, f, ...) \
  watched_call((void *) (fn), (long) (a), (long) (b), (long) (c), (long) (d), (long) (e), (long) (f))
