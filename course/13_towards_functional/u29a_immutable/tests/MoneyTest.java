import java.util.*;

class MoneyTest {
  public static void main(String[] args) throws Exception {
    Money price = Money.of(250);
    Money total = price.plus(Money.of(5)).times(2);
    Check.same("(2.50 + 0.05) x 2", () -> total.toString(), "$5.10");
    Check.same("price has not changed", () -> price.toString(), "$2.50");
    Check.same("zero is shared", () -> Money.of(0) == Money.of(0), true);
    Check.done();
  }
}
