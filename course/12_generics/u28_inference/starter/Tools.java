import java.util.ArrayList;
import java.util.List;

class Tools {
  static <T> T pick(T a, T b) {
    return a;
  }

  static <T extends Number> T number(T a, T b) {
    return a;
  }

  static <T> List<T> listOf(T a) {
    List<T> list = new ArrayList<>();
    list.add(a);
    return list;
  }
}
