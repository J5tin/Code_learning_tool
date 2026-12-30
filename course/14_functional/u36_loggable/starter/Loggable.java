final class Loggable<T> {
  private final T value;
  private final String log;

  private Loggable(T value, String log) {
    this.value = value;
    this.log = log;
  }

  public static <T> Loggable<T> of(T value) {
    return new Loggable<>(value, "");
  }

  public static <T> Loggable<T> of(T value, String log) {
    return new Loggable<>(value, log);
  }

  public <R> Loggable<R> map(Transformer<? super T, ? extends R> f) {
    return new Loggable<>(null, "");
  }

  public <R> Loggable<R> flatMap(Transformer<? super T, ? extends Loggable<? extends R>> f) {
    return new Loggable<>(null, "");
  }

  @Override
  public String toString() {
    return this.value + " | " + this.log;
  }
}
