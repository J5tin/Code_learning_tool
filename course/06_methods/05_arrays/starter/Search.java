public class Search {
  public static int indexOf(int[] values, int wanted) {
    for (int i = 0; i < values.length; i++) {
      if (values[i] == wanted) {
        return i;
      } else {
        return -1;
      }
    }
    return -1;
  }

  public static int[] doubled(int[] values) {
    for (int i = 0; i < values.length; i++) {
      values[i] = values[i] * 2;
    }
    return values;
  }
}
