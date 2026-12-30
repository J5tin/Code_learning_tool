import java.util.*;

class LoggableTest {
  public static void main(String[] args) throws Exception {
    Transformer<Integer, Loggable<Integer>> half = x -> Loggable.of(x / 2, "half " + x + "; ");
    Transformer<Integer, Loggable<Integer>> next = x -> Loggable.of(x + 1, "next " + x + "; ");
    Check.same("one step", () -> Loggable.of(12).flatMap(half).toString(), "6 | half 12; ");
    Check.same("two steps, in order", () -> Loggable.of(12).flatMap(half).flatMap(next).toString(),
        "7 | half 12; next 6; ");
    Check.same("map keeps the log", () -> Loggable.of(12).flatMap(half).map(x -> "n" + x).toString(),
        "n6 | half 12; ");
    int[] calls = {0};
    Loggable.of(1).flatMap(x -> {
      calls[0]++;
      return Loggable.of(x);
    });
    Check.same("f runs only once", () -> calls[0], 1);
    Check.done();
  }
}
