import java.util.*;

class Q1bTest {
  public static void main(String[] args) throws Exception {
    Producer<Integer> seven = () -> 7;
    Attempt<Number> number = Attempt.of(seven);
    Check.same("of", () -> number.toString(), "Success: 7");
    Check.same("of, throwing", () -> Attempt.of(() -> Integer.parseInt("x")).toString(),
        "Failure: For input string: \"x\"");
    Attempt<String> word = Attempt.success("tea");
    Transformer<Object, Integer> size = o -> o.toString().length();
    Attempt<Number> mapped = word.map(size);
    Check.same("map, with flexible types", () -> mapped.toString(), "Success: 3");
    Check.same("map, throwing", () -> word.map(s -> s.charAt(9)).toString().startsWith("Failure: "), true);
    Attempt<String> bad = Attempt.failure("no");
    Check.same("map on a failure", () -> bad.map(size).toString(), "Failure: no");
    int[] runs = {0};
    Attempt.of(() -> runs[0]++);
    Check.same("of runs at once", () -> runs[0], 1);
    Check.done();
  }
}
