class Money {
  private int cents;

  public Money(int cents) {
    this.cents = cents;
  }

  public void plus(Money other) {
    this.cents += other.cents;
  }

  public void times(int n) {
    this.cents *= n;
  }

  @Override
  public String toString() {
    return String.format("$%d.%02d", this.cents / 100, this.cents % 100);
  }
}
