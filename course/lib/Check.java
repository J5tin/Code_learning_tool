import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.lang.reflect.Field;
import java.lang.reflect.Modifier;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.Objects;
import java.util.concurrent.Callable;

/** The small test helper behind every "make the tests pass" exercise. */
public final class Check {
  private static int passed = 0;
  private static int failed = 0;

  private Check() {
  }

  /** A piece of code that may throw anything. */
  public interface Action {
    void run() throws Throwable;
  }

  /** The code should give exactly this value. */
  public static void same(String what, Callable<?> code, Object expected) {
    try {
      Object got = code.call();
      report(what, Objects.deepEquals(got, expected), show(expected), show(got));
    } catch (Throwable e) {
      report(what, false, show(expected), "an exception: " + e);
    }
  }

  /** The code should give this number, allowing for tiny rounding differences. */
  public static void near(String what, Callable<? extends Number> code, double expected) {
    try {
      double got = code.call().doubleValue();
      report(what, Math.abs(got - expected) < 1e-6, show(expected), show(got));
    } catch (Throwable e) {
      report(what, false, show(expected), "an exception: " + e);
    }
  }

  /** The code should print exactly this, ignoring the final line ending. */
  public static void prints(String what, Action code, String expected) {
    PrintStream real = System.out;
    ByteArrayOutputStream captured = new ByteArrayOutputStream();
    System.setOut(new PrintStream(captured, true, StandardCharsets.UTF_8));
    Throwable problem = null;
    try {
      code.run();
    } catch (Throwable e) {
      problem = e;
    } finally {
      System.setOut(real);
    }
    String got = captured.toString(StandardCharsets.UTF_8).stripTrailing();
    if (problem != null) {
      report(what, false, show(expected), "an exception: " + problem);
    } else {
      report(what, got.equals(expected.stripTrailing()), show(expected), show(got));
    }
  }

  /** The code should throw exactly this kind of exception. */
  public static void fails(String what, Class<? extends Throwable> expected, Action code) {
    try {
      code.run();
      report(what, false, expected.getSimpleName(), "no exception");
    } catch (Throwable e) {
      report(what, e.getClass() == expected, expected.getSimpleName(), e.toString());
    }
  }

  /** Every field should be private, apart from constants (static final). */
  public static void privateFields(Class<?> type) {
    String open = "";
    for (Field field : type.getDeclaredFields()) {
      int modifiers = field.getModifiers();
      boolean constant = Modifier.isStatic(modifiers) && Modifier.isFinal(modifiers);
      if (!Modifier.isPrivate(modifiers) && !constant && !field.isSynthetic()) {
        open += " " + field.getName();
      }
    }
    report("the fields are private", open.isEmpty(), "only private fields", "not private:" + open);
  }

  /** Call this last: it ends the program with an error if any check failed. */
  public static void done() {
    if (failed > 0) {
      System.out.println(failed + " of " + (passed + failed) + " checks failed.");
      System.exit(1);
    }
    System.out.println("All " + passed + " checks passed.");
    System.exit(0);
  }

  private static void report(String what, boolean ok, String expected, String got) {
    if (ok) {
      passed++;
      System.out.println("ok    " + what);
    } else {
      failed++;
      System.out.println("WRONG " + what);
      System.out.println("        expected: " + expected);
      System.out.println("        got:      " + got);
    }
  }

  private static String show(Object value) {
    if (value instanceof String text) {
      return '"' + text + '"';
    }
    String text = Arrays.deepToString(new Object[] {value});
    return text.substring(1, text.length() - 1);
  }
}
