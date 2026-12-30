final class Money {
  private static final Money ZERO = new Money(0);
  private final int cents;

  private Money(int cents) {
    this.cents = cents;
  }

  public static Money of(int cents) {
    if (cents == 0) {
      return new Money(0);
    }
    return new Money(cents);
  }

  public Money plus(Money other) {
    return Money.of(this.cents + other.cents);
  }

  public Money times(int n) {
    return Money.of(this.cents * n);
  }

  @Override
  public String toString() {
    return String.format("$%d.%02d", this.cents / 100, this.cents % 100);
  }
}
