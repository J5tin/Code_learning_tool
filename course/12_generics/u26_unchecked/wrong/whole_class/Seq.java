@SuppressWarnings({"unchecked", "rawtypes"})
class Seq<T> {
  private T[] array;

  public Seq(int size) {
    // Safe: the array is private, and only set() puts items in, all of type T.
    @SuppressWarnings("unchecked")
    T[] temp = (T[]) new Object[size];
    this.array = temp;
  }

  public static <T> Seq<T> empty() {
    return new Seq<>(0);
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
