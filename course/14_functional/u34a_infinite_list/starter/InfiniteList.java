class InfiniteList<T> {
  private final Producer<T> head;
  private final Producer<InfiniteList<T>> tail;

  private InfiniteList(Producer<T> head, Producer<InfiniteList<T>> tail) {
    this.head = head;
    this.tail = tail;
  }

  public static <T> InfiniteList<T> generate(Producer<T> p) {
    return new InfiniteList<>(null, null);
  }

  public static <T> InfiniteList<T> iterate(T x, Transformer<T, T> f) {
    return new InfiniteList<>(null, null);
  }

  public T head() {
    return this.head.produce();
  }

  public InfiniteList<T> tail() {
    return this.tail.produce();
  }

  public T get(int n) {
    return null;
  }

  public <R> InfiniteList<R> map(Transformer<? super T, ? extends R> f) {
    return new InfiniteList<>(null, null);
  }
}
