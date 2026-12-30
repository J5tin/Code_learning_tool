class Lazy<T> {
  private final Producer<? extends T> producer;
  private T value = null;
  private boolean evaluated = false;

  private Lazy(Producer<? extends T> producer) {
    this.producer = producer;
  }

  public static <T> Lazy<T> of(Producer<? extends T> producer) {
    return new Lazy<>(producer);
  }

  public T get() {
    if (!this.evaluated) {
      this.value = this.producer.produce();
      this.evaluated = true;
    }
    return this.value;
  }

  public <R> Lazy<R> map(Transformer<? super T, ? extends R> f) {
    return Lazy.of(() -> f.transform(this.get()));
  }

  public <R> Lazy<R> flatMap(Transformer<? super T, ? extends Lazy<? extends R>> f) {
    R r = f.transform(this.get()).get(); return Lazy.of(() -> r);
  }

  @Override
  public String toString() {
    return this.evaluated ? "" + this.value : "?";
  }
}
