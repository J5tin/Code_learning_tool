class Order {
  public static final double GST_RATE = 0.09;
  private static int lastNumber = 0;
  private int number;
  private double price;

  public Order(double price) {
    
    this.price = price;
  }

  public int number() {
    return ++Order.lastNumber;
  }

  public double total() {
    return this.price * (1 + Order.GST_RATE);
  }
}
