/** Holds one value (some) or nothing at all (none). */
abstract class Maybe<T> {
  private static final Maybe<Object> NONE = new None();

  public static <T> Maybe<T> none() {
    // Safe: None never holds or returns a T.
    @SuppressWarnings("unchecked")
    Maybe<T> none = (Maybe<T>) (Maybe<?>) new None();
    return none;
  }

  public static <T> Maybe<T> some(T value) {
    return new Some<>(value);
  }

  public static <T> Maybe<T> of(T value) {
    return value == null ? none() : some(value);
  }

  public abstract <R> Maybe<R> map(Transformer<? super T, ? extends R> transformer);

  public abstract Maybe<T> filter(BooleanCondition<? super T> condition);

  public abstract <R> Maybe<R> flatMap(
      Transformer<? super T, ? extends Maybe<? extends R>> transformer);

  public abstract T orElse(T other);

  public abstract T orElseGet(Producer<? extends T> producer);

  private static class None extends Maybe<Object> {
    @Override
    public <R> Maybe<R> map(Transformer<? super Object, ? extends R> transformer) {
      return none();
    }

    @Override
    public Maybe<Object> filter(BooleanCondition<? super Object> condition) {
      return this;
    }

    @Override
    public <R> Maybe<R> flatMap(
        Transformer<? super Object, ? extends Maybe<? extends R>> transformer) {
      return none();
    }

    @Override
    public Object orElse(Object other) {
      return other;
    }

    @Override
    public Object orElseGet(Producer<? extends Object> producer) {
      return producer.produce();
    }

    @Override
    public String toString() {
      return "[]";
    }
  }

  private static class Some<T> extends Maybe<T> {
    private final T value;

    Some(T value) {
      this.value = value;
    }

    @Override
    public <R> Maybe<R> map(Transformer<? super T, ? extends R> transformer) {
      return some(transformer.transform(this.value));
    }

    @Override
    public Maybe<T> filter(BooleanCondition<? super T> condition) {
      return condition.test(this.value) ? this : none();
    }

    @Override
    public <R> Maybe<R> flatMap(
        Transformer<? super T, ? extends Maybe<? extends R>> transformer) {
      // Safe: a Maybe only gives values out, so Maybe<? extends R> works as Maybe<R>.
      @SuppressWarnings("unchecked")
      Maybe<R> result = (Maybe<R>) transformer.transform(this.value);
      return result;
    }

    @Override
    public T orElse(T other) {
      return this.value;
    }

    @Override
    public T orElseGet(Producer<? extends T> producer) {
      return this.value;
    }

    @Override
    public String toString() {
      return "[" + this.value + "]";
    }
  }
}
