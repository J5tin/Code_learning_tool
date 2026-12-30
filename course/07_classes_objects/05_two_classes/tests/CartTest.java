import java.util.*;

class CartTest {
  public static void main(String[] args) throws Exception {
    Cart cart = new Cart(3);
    Check.same("an empty cart costs 0", () -> cart.total(), 0);
    Check.same("an empty cart has nothing", () -> cart.mostExpensive(), "nothing");
    Check.same("add a pen", () -> cart.add(new Item("pen", 2)), true);
    Check.same("add a lamp", () -> cart.add(new Item("lamp", 30)), true);
    Check.same("total with one free place", () -> cart.total(), 32);
    Check.same("add a mug", () -> cart.add(new Item("mug", 8)), true);
    Check.same("the cart is full", () -> cart.add(new Item("sofa", 900)), false);
    Check.same("total", () -> cart.total(), 40);
    Check.same("mostExpensive()", () -> cart.mostExpensive(), "lamp");
    Check.done();
  }
}
