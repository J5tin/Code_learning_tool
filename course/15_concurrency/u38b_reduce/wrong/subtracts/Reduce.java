class Reduce {
  static final Reduction<Integer, Integer> SUM_PLUS_100 =
      new Reduction<>(0, (a, b) -> a + b, (a, b) -> a + b, x -> x + 100);

  static final Reduction<Integer, Integer> PRODUCT =
      new Reduction<>(1, (a, b) -> a * b, (a, b) -> a * b, x -> x);

  static final Reduction<String, Integer> LETTERS =
      new Reduction<>(0, (n, word) -> n + word.length(), (a, b) -> a - b, x -> x);
}
