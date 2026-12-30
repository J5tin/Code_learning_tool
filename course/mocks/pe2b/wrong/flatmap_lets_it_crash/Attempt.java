abstract class Attempt<T> {
  private Attempt() {
  }

  public static <T> Attempt<T> success(T value) {
    return new Success<>(value);
  }

  public static <T> Attempt<T> failure(String reason) {
    return new Failure<>(reason);
  }

  public static <T> Attempt<T> of(Producer<? extends T> producer) {
    try {
      return success(producer.produce());
    } catch (RuntimeException e) {
      return failure(e.getMessage());
    }
  }

  public abstract T orElse(T other);

  public abstract <R> Attempt<R> map(Transformer<? super T, ? extends R> fn);

  public abstract <R> Attempt<R> flatMap(
      Transformer<? super T, ? extends Attempt<? extends R>> fn);

  public abstract Attempt<T> recover(Transformer<? super String, ? extends T> fn);

  private static class Success<T> extends Attempt<T> {
    private final T value;

    public Success(T value) {
      this.value = value;
    }

    @Override
    public T orElse(T other) {
      return this.value;
    }

    @Override
    public <R> Attempt<R> map(Transformer<? super T, ? extends R> fn) {
      return Attempt.of(() -> fn.transform(this.value));
    }

    @Override
    public <R> Attempt<R> flatMap(Transformer<? super T, ? extends Attempt<? extends R>> fn) {
      try {
        return fn.transform(this.value).map(result -> result);
      } catch (IllegalStateException e) {
        return failure(e.getMessage());
      }
    }

    @Override
    public Attempt<T> recover(Transformer<? super String, ? extends T> fn) {
      return this;
    }

    @Override
    public String toString() {
      return "Success: " + this.value;
    }
  }

  private static class Failure<T> extends Attempt<T> {
    private final String reason;

    public Failure(String reason) {
      this.reason = reason;
    }

    @Override
    public T orElse(T other) {
      return other;
    }

    @Override
    public <R> Attempt<R> map(Transformer<? super T, ? extends R> fn) {
      return failure(this.reason);
    }

    @Override
    public <R> Attempt<R> flatMap(Transformer<? super T, ? extends Attempt<? extends R>> fn) {
      return failure(this.reason);
    }

    @Override
    public Attempt<T> recover(Transformer<? super String, ? extends T> fn) {
      return Attempt.of(() -> fn.transform(this.reason));
    }

    @Override
    public String toString() {
      return "Failure: " + this.reason;
    }
  }
}
