import java.util.List;
import java.util.stream.IntStream;
import java.util.stream.Stream;

class Orders {
  static int total(List<Integer> prices) {
    return prices.stream()
        .filter(price -> price >= 10)
        .reduce(0, (a, b) -> a + b);
  }

  static List<String> names(List<String> words) {
    return words.stream()
        .filter(word -> word.length() > 3)
        .map(word -> word.toUpperCase())
        .toList();
  }

  static boolean isPrime(int n) {
    return n >= 2 && IntStream.range(2, n).noneMatch(d -> n % d == 0);
  }

  static List<Integer> firstSquares(int n) {
    return Stream.iterate(1, x -> x + 1)
        .map(x -> x * x)
        .limit(n)
        .toList();
  }
}
