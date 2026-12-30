class InfiniteList<T> {
  private final Producer<T> head;
  private final Producer<InfiniteList<T>> tail;

  private InfiniteList(Producer<T> head, Producer<InfiniteList<T>> tail) {
    this.head = head;
    this.tail = tail;
  }

  public static <T> InfiniteList<T> generate(Producer<T> p) {
    return new InfiniteList<>(p, () -> generate(p));
  }

  public static <T> InfiniteList<T> iterate(T x, Transformer<T, T> f) {
    return new InfiniteList<>(() -> x, () -> iterate(f.transform(x), f));
  }

  public T head() {
    return this.head.produce();
  }

  public InfiniteList<T> tail() {
    return this.tail.produce();
  }

  public T get(int n) {
    if (n == 0) {
      return this.head();
    }
    return this.tail().get(n - 1);
  }

  public <R> InfiniteList<R> map(Transformer<? super T, ? extends R> f) {
    R first = f.transform(this.head()); return new InfiniteList<>(() -> first, () -> this.tail().map(f));
  }
}
