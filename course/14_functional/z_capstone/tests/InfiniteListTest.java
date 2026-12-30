import java.util.*;

class InfiniteListTest {
  public static void main(String[] args) throws Exception {
    InfiniteList<Integer> numbers = InfiniteList.iterate(1, x -> x + 1);
    Check.same("take(4)", () -> numbers.take(4), List.of(1, 2, 3, 4));
    Check.same("take(0)", () -> numbers.take(0), List.of());
    Check.same("map", () -> numbers.map(x -> x * x).take(4), List.of(1, 4, 9, 16));
    Check.same("filter", () -> numbers.filter(x -> x % 3 == 0).take(3), List.of(3, 6, 9));
    Check.same("filter, map, filter", () -> numbers.filter(x -> x % 2 == 0).map(x -> x + 1)
        .filter(x -> x % 5 == 0).take(3), List.of(5, 15, 25));
    Check.same("head of a filtered list", () -> numbers.filter(x -> x > 50).head(), 51);
    Check.same("tail of a filtered list", () -> numbers.filter(x -> x > 50).tail().head(), 52);
    int[] tests = {0};
    InfiniteList<Integer> big = numbers.filter(x -> {
      tests[0]++;
      return x > 3;
    });
    Check.same("filter itself tests nothing", () -> tests[0], 0);
    big.head();
    big.head();
    Check.same("each element is tested only once", () -> tests[0], 4);
    Check.done();
  }
}
