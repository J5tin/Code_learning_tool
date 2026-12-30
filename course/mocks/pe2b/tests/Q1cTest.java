import java.util.*;

class Q1cTest {
  public static void main(String[] args) throws Exception {
    Transformer<Object, Attempt<Integer>> size = o -> Attempt.success(o.toString().length());
    Transformer<Integer, Attempt<Integer>> half =
        n -> n % 2 == 0 ? Attempt.success(n / 2) : Attempt.failure(n + " is odd");
    Attempt<String> word = Attempt.success("milk");
    Attempt<Number> number = word.flatMap(size);
    Check.same("flatMap, with flexible types", () -> number.toString(), "Success: 4");
    Check.same("a chain", () -> word.flatMap(size).flatMap(half).flatMap(half).toString(), "Success: 1");
    Check.same("stops at the first failure", () -> word.flatMap(size).flatMap(half).flatMap(half)
        .flatMap(half).flatMap(half).toString(), "Failure: 1 is odd");
    Check.same("left identity", () -> Attempt.success(6).flatMap(half).toString(), half.transform(6).toString());
    Check.same("right identity", () -> word.flatMap(s -> Attempt.success(s)).toString(), word.toString());
    Attempt<Number> lost = Attempt.failure("lost");
    Transformer<Object, Integer> zero = o -> 0;
    Check.same("recover", () -> lost.recover(zero).toString(), "Success: 0");
    Check.same("recover sees the reason", () -> lost.recover(s -> s.length()).toString(), "Success: 4");
    Check.same("flatMap, throwing", () -> word.flatMap(s -> {
      throw new IllegalArgumentException("bad");
    }).toString(), "Failure: bad");
    Check.same("recover, throwing", () -> lost.recover(s -> Integer.parseInt("x")).toString(),
        "Failure: For input string: \"x\"");
    Check.same("recover on a success", () -> word.recover(s -> "x").toString(), "Success: milk");
    Check.done();
  }
}
