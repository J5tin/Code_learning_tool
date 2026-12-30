public class Cart {
  private Item[] items;
  private int count;

  public Cart(int size) {
    this.items = new Item[size];
    this.count = 0;
  }

  public boolean add(Item item) {
    if (count == items.length) {
      return false;
    }
    items[count] = item;
    count++;
    return true;
  }

  public int total() {
    int total = 0;
    for (int i = 0; i < items.length; i++) {
      total += items[i].getPrice();
    }
    return total;
  }

  public String mostExpensive() {
    if (count == 0) {
      return "nothing";
    }
    Item best = items[0];
    for (int i = 1; i < count; i++) {
      if (items[i].getPrice() > best.getPrice()) {
        best = items[i];
      }
    }
    return best.getName();
  }
}
