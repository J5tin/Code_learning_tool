class Order {
  private int lastNumber = 0;
  private int number;
  private double price;

  public Order(double price) {
    this.lastNumber++;
    this.number = this.lastNumber;
    this.price = price;
  }

  public int number() {
    return this.number;
  }

  public double total() {
    return this.price * (1 + 0.09);
  }
}
