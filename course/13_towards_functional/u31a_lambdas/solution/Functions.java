class Functions {
  static final Transformer<Integer, Transformer<Integer, Integer>> MULTIPLY = x -> y -> x * y;
  static final Transformer<Integer, Integer> TRIPLE = MULTIPLY.transform(3);

  static <T, S, R> Transformer<T, R> chain(Transformer<T, S> f, Transformer<S, R> g) {
    return x -> g.transform(f.transform(x));
  }

  static <T> Transformer<T, T> twice(Transformer<T, T> f) {
    return chain(f, f);
  }
}
