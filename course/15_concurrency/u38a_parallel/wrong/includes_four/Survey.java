import java.util.List;
import java.util.stream.IntStream;

class Survey {
  static long countLong(List<String> words) {
    return words.parallelStream()
        .filter(word -> word.length() >= 4)
        .count();
  }

  static List<Integer> squares(int n) {
    return IntStream.rangeClosed(1, n)
        .parallel()
        .mapToObj(x -> x * x)
        .toList();
  }
}
