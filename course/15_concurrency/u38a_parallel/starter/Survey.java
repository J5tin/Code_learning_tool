import java.util.ArrayList;
import java.util.List;
import java.util.stream.IntStream;

class Survey {
  static long countLong(List<String> words) {
    long count = 0;
    for (String word : words) {
      if (word.length() > 4) {
        count++;
      }
    }
    return count;
  }

  static List<Integer> squares(int n) {
    List<Integer> result = new ArrayList<>();
    for (int i = 1; i <= n; i++) {
      result.add(i * i);
    }
    return result;
  }
}
