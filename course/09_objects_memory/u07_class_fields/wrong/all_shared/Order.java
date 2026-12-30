class Order {
  public static final double GST_RATE = 0.09;
  private static int lastNumber = 0;
  private static int number;
  private double price;

  public Order(double price) {
    Order.lastNumber++;
    this.number = Order.lastNumber;
    this.price = price;
  }

  public int number() {
    return this.number;
  }

  public double total() {
    return this.price * (1 + Order.GST_RATE);
  }
}
