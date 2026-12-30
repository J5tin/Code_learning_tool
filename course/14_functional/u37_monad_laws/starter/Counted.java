final class Counted<T> {
  private final T value;
  private final int steps;

  private Counted(T value, int steps) {
    this.value = value;
    this.steps = steps;
  }

  public static <T> Counted<T> of(T value) {
    return new Counted<>(value, 1);
  }

  public static <T> Counted<T> step(T value) {
    return new Counted<>(value, 1);
  }

  public <R> Counted<R> flatMap(Transformer<? super T, ? extends Counted<? extends R>> f) {
    Counted<? extends R> result = f.transform(this.value);
    return new Counted<>(result.value, Math.max(this.steps, result.steps) + 1);
  }

  @Override
  public String toString() {
    return this.value + " in " + this.steps + " steps";
  }
}
