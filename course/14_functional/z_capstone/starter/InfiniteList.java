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
    return null;
  }

  public InfiniteList<T> tail() {
    return this;
  }

  public <R> InfiniteList<R> map(Transformer<? super T, ? extends R> f) {
    return new InfiniteList<>(null, null);
  }

  public InfiniteList<T> filter(BooleanCondition<? super T> c) {
    return this;
  }

  public ArrayList<T> take(int n) {
    return new ArrayList<>();
  }
}
