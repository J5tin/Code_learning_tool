import java.util.NoSuchElementException;

class Stack<T> {
  private final T[] items;
  private int size = 0;

  public Stack(int capacity) {
    // Safe: the array is private, and only push() stores items, all of type T.
    @SuppressWarnings("unchecked")
    T[] temp = (T[]) new Object[capacity];
    this.items = temp;
  }

  public boolean push(T item) {
    if (this.size == this.items.length) {
      return false;
    }
    this.items[this.size] = item;
    this.size++;
    return true;
  }

  public T pop() {
    if (this.size == 0) {
      throw new NoSuchElementException();
    }
    this.size--;
    return this.items[this.size];
  }

  public int size() {
    return this.size;
  }

  public void pushAll(Stack<? extends T> other) {
    while (other.size() > 0 && this.size < this.items.length) {
      this.push(other.pop());
    }
  }

  public static <T extends Comparable<? super T>> T largest(Stack<T> stack) {
    T best = null;
    while (stack.size() > 1) {
      T item = stack.pop();
      if (best == null || item.compareTo(best) > 0) {
        best = item;
      }
    }
    return best;
  }
}
