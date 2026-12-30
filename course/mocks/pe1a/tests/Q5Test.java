import java.util.*;

class Q5Test {
  public static void main(String[] args) throws Exception {
    Nursery n = new Nursery(6);
    Check.same("empty", () -> n.bill(), 0);
    n.addFern("A", 3);
    Check.same("healthy", () -> n.bill(), 0);
    n.addFern("B", 5);
    Check.same("a fern 2 days over", () -> n.bill(), 7);
    n.addOrchid("C", 4);
    Check.same("and an orchid 1 day over", () -> n.bill(), 19);
    n.addCactus("D", 40);
    Check.same("and a cactus", () -> n.bill(), 21);
    n.water(1);
    Check.same("after watering B", () -> n.bill(), 14);
    Check.done();
  }
}
