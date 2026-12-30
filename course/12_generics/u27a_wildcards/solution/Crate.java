import java.util.ArrayList;

class Crate<T> {
  private ArrayList<T> items = new ArrayList<>();

  public void add(T item) {
    this.items.add(item);
  }

  public int size() {
    return this.items.size();
  }

  public void copyFrom(Crate<? extends T> source) {
    for (T item : source.items) {
      this.add(item);
    }
  }

  public void copyTo(Crate<? super T> target) {
    for (T item : this.items) {
      target.add(item);
    }
  }

  public int countIf(BooleanCondition<? super T> condition) {
    int count = 0;
    for (T item : this.items) {
      if (condition.test(item)) {
        count++;
      }
    }
    return count;
  }
}
