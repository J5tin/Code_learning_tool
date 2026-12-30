class Seq<T> {
  private T[] array;

  public Seq(int size) {
    this.array = (T[]) new Object[size];
  }

  public static <T> Seq<T> empty() {
    return new Seq(0);
  }

  public void set(int index, T item) {
    this.array[index] = item;
  }

  public T get(int index) {
    return this.array[index];
  }

  public int size() {
    return this.array.length;
  }
}
