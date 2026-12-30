public class Search {
  public static int indexOf(int[] values, int wanted) {
    for (int i = 0; i < values.length - 1; i++) {
      if (values[i] == wanted) {
        return i;
      }
    }
    return -1;
  }

  public static int[] doubled(int[] values) {
    int[] result = new int[values.length];
    for (int i = 0; i < values.length; i++) {
      result[i] = values[i] * 2;
    }
    return result;
  }
}
