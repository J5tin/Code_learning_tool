import java.util.*;

class MoneyTest {
  public static void main(String[] args) throws Exception {
    Check.near("withTax(100.0)", () -> Money.withTax(100.0), 109.0);
    Check.near("withTax(50.0)", () -> Money.withTax(50.0), 54.5);
    Check.prints("withTax prints nothing", () -> Money.withTax(1.0), "");
    Check.near("change(20.0, 12.5)", () -> Money.change(20.0, 12.5), 7.5);
    Check.same("larger(4, 9)", () -> Money.larger(4, 9), 9);
    Check.same("larger(9, 4)", () -> Money.larger(9, 4), 9);
    Check.same("larger(-3, -5)", () -> Money.larger(-3, -5), -3);
    Check.done();
  }
}
