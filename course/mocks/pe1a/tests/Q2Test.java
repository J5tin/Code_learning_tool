import java.util.*;

class Q2Test {
  public static void main(String[] args) throws Exception {
    Nursery n = new Nursery(9);
    Check.same("empty", () -> n.all(), "");
    n.addFern("A", 3);
    Check.same("nothing wilted at the limit", () -> n.wilted(), "");
    n.addFern("B", 4);
    n.addFern("C", 0);
    n.addFern("D", 9);
    Check.same("all", () -> n.all(), "0: A (3 days)\n1: B (4 days)\n2: C (0 days)\n3: D (9 days)");
    Check.same("wilted keep their numbers", () -> n.wilted(), "1: B (4 days)\n3: D (9 days)");
    Check.done();
  }
}
