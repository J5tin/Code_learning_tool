import java.util.ArrayList;

class InfiniteList<T> {
  private final Lazy<Maybe<T>> head;
  private final Lazy<InfiniteList<T>> tail;

  private InfiniteList(Lazy<Maybe<T>> head, Lazy<InfiniteList<T>> tail) {
    this.head = head;
    this.tail = tail;
  }

  public static <T> InfiniteList<T> iterate(T x, Transformer<T, T> f) {
    return new InfiniteList<>(
        Lazy.of(() -> Maybe.some(x)),
        Lazy.of(() -> iterate(f.transform(x), f)));
  }

  public T head() {
    return this.head.get().orElseGet(() -> this.tail.get().head());
  }

  public InfiniteList<T> tail() {
    return this.head.get()
        .map(x -> this.tail.get())
        .orElseGet(() -> this.tail.get().tail());
  }

  public <R> InfiniteList<R> map(Transformer<? super T, ? extends R> f) {
    return new InfiniteList<>(
        Lazy.of(() -> this.head.get().map(f)),
        Lazy.of(() -> this.tail.get().map(f)));
  }

  public InfiniteList<T> filter(BooleanCondition<? super T> c) { c.test(this.head());
    return new InfiniteList<>(
        Lazy.of(() -> this.head.get().filter(c)),
        Lazy.of(() -> this.tail.get().filter(c)));
  }

  public ArrayList<T> take(int n) {
    ArrayList<T> result = new ArrayList<>();
    InfiniteList<T> list = this;
    for (int i = 0; i < n; i++) {
      result.add(list.head());
      list = list.tail();
    }
    return result;
  }
}
