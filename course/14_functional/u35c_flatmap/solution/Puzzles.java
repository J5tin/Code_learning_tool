import java.util.List;
import java.util.stream.IntStream;
import java.util.stream.Stream;

class Puzzles {
  static List<String> words(List<String> lines) {
    return lines.stream()
        .flatMap(line -> Stream.of(line.split(" ")))
        .toList();
  }

  static List<String> pairs(int n) {
    return IntStream.rangeClosed(1, n).boxed()
        .flatMap(a -> IntStream.rangeClosed(a + 1, n).mapToObj(b -> a + "-" + b))
        .toList();
  }

  static List<Integer> collatz(int n) {
    return Stream.concat(
        Stream.iterate(n, x -> x != 1, x -> x % 2 == 0 ? x / 2 : 3 * x + 1),
        Stream.of(1)).toList();
  }
}
