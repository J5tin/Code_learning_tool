import java.util.*;

class CrateTest {
  public static void main(String[] args) throws Exception {
    Crate<Integer> ints = new Crate<>();
    ints.add(1);
    ints.add(2);
    Crate<Number> numbers = new Crate<>();
    numbers.add(0.5);
    numbers.copyFrom(ints);
    Check.same("copy Integers into a crate of Numbers", () -> numbers.size(), 3);
    ints.copyTo(numbers);
    Crate<Object> anything = new Crate<>();
    ints.copyTo(anything);
    Check.same("copyTo a crate of Numbers", () -> numbers.size(), 5);
    Check.same("copyTo a crate of Objects", () -> anything.size(), 2);
    BooleanCondition<Object> isInteger = o -> o instanceof Integer;
    BooleanCondition<Number> big = n -> n.intValue() > 1;
    Check.same("a condition on any Number", () -> ints.countIf(big), 1);
    Check.same("a condition on any Object", () -> numbers.countIf(isInteger), 4);
    Check.done();
  }
}
