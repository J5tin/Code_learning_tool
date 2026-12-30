public class Cart {
  private Item[] items;
  private int count;

  public Cart(int size) {
    this.items = new Item[size];
    this.count = 0;
  }

  public boolean add(Item item) {
    return false;
  }

  public int total() {
    return 0;
  }

  public String mostExpensive() {
    return "nothing";
  }
}
