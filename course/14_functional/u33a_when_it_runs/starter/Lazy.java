/** A value that is worked out at most once, and only when needed. */
class Lazy<T> {
  private Producer<? extends T> producer;
  private T value;
  private boolean evaluated;

  private Lazy(Producer<? extends T> producer) {
    this.producer = producer;
    this.evaluated = false;
  }

  public static <T> Lazy<T> of(Producer<? extends T> producer) {
    return new Lazy<>(producer);
  }

  public T get() {
    if (!this.evaluated) {
      this.value = this.producer.produce();
      this.evaluated = true;
      this.producer = null;
    }
    return this.value;
  }
}
