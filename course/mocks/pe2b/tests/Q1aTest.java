import java.util.*;

class Q1aTest {
  public static void main(String[] args) throws Exception {
    Attempt<Integer> good = Attempt.success(5);
    Attempt<Integer> bad = Attempt.failure("too late");
    Check.same("a success", () -> good.toString(), "Success: 5");
    Check.same("a failure", () -> bad.toString(), "Failure: too late");
    Check.same("orElse on a success", () -> good.orElse(9), 5);
    Check.same("orElse on a failure", () -> bad.orElse(9), 9);
    Check.same("a null value", () -> Attempt.success(null).toString(), "Success: null");
    Check.same("two private static nested classes that extend Attempt", () -> Arrays.stream(
        Attempt.class.getDeclaredClasses()).filter(c -> (c.getModifiers() & 10) == 10
            && c.getSuperclass() == Attempt.class).map(c -> c.getSimpleName()).sorted().toList(),
        List.of("Failure", "Success"));
    Check.same("Attempt is abstract", () -> (Attempt.class.getModifiers() & 1024) != 0, true);
    Check.done();
  }
}
