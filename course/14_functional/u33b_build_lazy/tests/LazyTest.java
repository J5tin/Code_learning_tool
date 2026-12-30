import java.util.*;

class LazyTest {
  public static void main(String[] args) throws Exception {
    int[] runs = {0};
    Lazy<Integer> five = Lazy.of(() -> {
      runs[0]++;
      return 5;
    });
    Lazy<Integer> six = five.map(x -> x + 1);
    Lazy<String> text = five.flatMap(x -> Lazy.of(() -> "n" + x));
    Check.same("nothing has run yet", () -> runs[0], 0);
    Check.same("toString() before", () -> five.toString(), "?");
    Check.same("map", () -> six.get(), 6);
    Check.same("flatMap", () -> text.get(), "n5");
    Check.same("get", () -> five.get() + five.get(), 10);
    Check.same("the work was done once", () -> runs[0], 1);
    Check.same("toString() after", () -> five.toString(), "5");
    int[] nullRuns = {0};
    Lazy<String> nothing = Lazy.of(() -> {
      nullRuns[0]++;
      return null;
    });
    nothing.get();
    nothing.get();
    Check.same("a null result is remembered too", () -> nullRuns[0], 1);
    Check.done();
  }
}
