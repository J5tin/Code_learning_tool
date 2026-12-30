class Largest {
  static Integer largest(Integer[] values) {
    Integer best = null;
    for (Integer value : values) {
      if (best == null || value > best) {
        best = value;
      }
    }
    return best;
  }
}
