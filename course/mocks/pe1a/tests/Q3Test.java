import java.util.*;

class Q3Test {
  public static void main(String[] args) throws Exception {
    Nursery n = new Nursery(4);
    n.addFern("A", 3);
    n.addFern("B", 1);
    n.dayPasses();
    Check.same("a day later", () -> n.all(), "0: A (4 days)\n1: B (2 days)");
    Check.same("A wilts", () -> n.wilted(), "0: A (4 days)");
    Check.same("water A", () -> n.water(0), "Watered: A (0 days)");
    Check.same("A recovers", () -> n.wilted(), "");
    n.dayPasses();
    Check.same("both age", () -> n.all(), "0: A (1 days)\n1: B (3 days)");
    Check.done();
  }
}
