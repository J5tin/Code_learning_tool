class Functions {
  static final Transformer<Integer, Transformer<Integer, Integer>> MULTIPLY = x -> y -> 0;
  static final Transformer<Integer, Integer> TRIPLE = x -> 0;

  static <T, S, R> Transformer<T, R> chain(Transformer<T, S> f, Transformer<S, R> g) {
    return x -> null;
  }

  static <T> Transformer<T, T> twice(Transformer<T, T> f) {
    return x -> x;
  }
}
