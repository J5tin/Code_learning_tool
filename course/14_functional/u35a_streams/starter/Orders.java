import java.util.ArrayList;
import java.util.List;
import java.util.stream.IntStream;
import java.util.stream.Stream;

class Orders {
  static int total(List<Integer> prices) {
    int total = 0;
    for (int price : prices) {
      if (price >= 10) {
        total += price;
      }
    }
    return total;
  }

  static List<String> names(List<String> words) {
    List<String> result = new ArrayList<>();
    for (String word : words) {
      if (word.length() > 3) {
        result.add(word.toUpperCase());
      }
    }
    return result;
  }

  static boolean isPrime(int n) {
    for (int d = 2; d < n; d++) {
      if (n % d == 0) {
        return false;
      }
    }
    return n >= 2;
  }

  static List<Integer> firstSquares(int n) {
    List<Integer> result = new ArrayList<>();
    for (int i = 1; i <= n; i++) {
      result.add(i * i);
    }
    return result;
  }
}
