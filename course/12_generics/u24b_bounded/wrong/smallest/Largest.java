class Largest {
  static <T extends Comparable<T>> T largest(T[] values) {
    T best = null;
    for (T value : values) {
      if (best == null || value.compareTo(best) < 0) {
        best = value;
      }
    }
    return best;
  }
}
