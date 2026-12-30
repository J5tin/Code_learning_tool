import java.util.*;

class OrderTest {
  public static void main(String[] args) throws Exception {
    Order first = new Order(100);
    Order second = new Order(50);
    Check.same("second order, asked first", () -> second.number(), 2);
    Check.same("first order", () -> first.number(), 1);
    Check.same("asking again changes nothing", () -> first.number(), 1);
    Check.same("second order", () -> second.number(), 2);
    Check.near("total", () -> first.total(), 109);
    Check.done();
  }
}
