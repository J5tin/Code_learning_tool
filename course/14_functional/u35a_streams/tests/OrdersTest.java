import java.util.*;

class OrdersTest {
  public static void main(String[] args) throws Exception {
    Check.same("total", () -> Orders.total(List.of(5, 10, 20, 9)), 30);
    Check.same("total of nothing", () -> Orders.total(List.of()), 0);
    Check.same("names", () -> Orders.names(List.of("teh", "kopi", "milo", "ice")), List.of("KOPI", "MILO"));
    Check.same("isPrime(2)", () -> Orders.isPrime(2), true);
    Check.same("isPrime(1)", () -> Orders.isPrime(1), false);
    Check.same("isPrime(9)", () -> Orders.isPrime(9), false);
    Check.same("isPrime(97)", () -> Orders.isPrime(97), true);
    Check.same("firstSquares(5)", () -> Orders.firstSquares(5), List.of(1, 4, 9, 16, 25));
    Check.done();
  }
}
