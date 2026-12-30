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
    return this.producer.produce();
  }

  public <R> Lazy<R> map(Transformer<? super T, ? extends R> f) {
    R result = f.transform(this.get());
    return Lazy.of(() -> result);
  }

  public <R> Lazy<R> flatMap(Transformer<? super T, ? extends Lazy<? extends R>> f) {
    return null;
  }

  @Override
  public String toString() {
    return "?";
  }
}
