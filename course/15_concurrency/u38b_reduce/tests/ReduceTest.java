import java.util.*;

class ReduceTest {
  public static void main(String[] args) throws Exception {
    List<Integer> numbers = List.of(1, 2, 3, 4);
    List<String> words = List.of("mind", "the", "gap");
    for (int i = 0; i <= 4; i++) {
      int cut = i;
      Check.same("SUM_PLUS_100, cut at " + cut, () -> Reduce.SUM_PLUS_100.run(numbers, cut), 110);
      Check.same("PRODUCT, cut at " + cut, () -> Reduce.PRODUCT.run(numbers, cut), 24);
    }
    for (int i = 0; i <= 3; i++) {
      int cut = i;
      Check.same("LETTERS, cut at " + cut, () -> Reduce.LETTERS.run(words, cut), 10);
    }
    Check.same("SUM_PLUS_100, not cut", () -> Reduce.SUM_PLUS_100.run(numbers), 110);
    Check.same("SUM_PLUS_100, in three pieces", () -> Reduce.SUM_PLUS_100.run(numbers, 1, 3), 110);
    Check.same("LETTERS, in three pieces", () -> Reduce.LETTERS.run(words, 1, 2), 10);
    Check.same("SUM_PLUS_100 of nothing", () -> Reduce.SUM_PLUS_100.run(List.of(), 0), 100);
    Check.done();
  }
}
