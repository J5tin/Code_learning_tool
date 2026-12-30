import java.util.*;

class PairTest {
  public static void main(String[] args) throws Exception {
    Pair<String, Integer> pair = new Pair<>("Mei", 20);
    String name = pair.getFirst();
    int age = pair.getSecond();
    Check.same("getFirst(), without a cast", () -> name, "Mei");
    Check.same("getSecond(), without a cast", () -> age, 20);
    Pair<Integer, String> swapped = pair.swap();
    Check.same("swap()", () -> swapped.getFirst() + " " + swapped.getSecond(), "20 Mei");
    Check.same("Pair.of", () -> Pair.of('a', 2.5).getSecond(), 2.5);
    Check.done();
  }
}
