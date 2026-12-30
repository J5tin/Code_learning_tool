import java.util.*;

class Q1Test {
  public static void main(String[] args) throws Exception {
    Nursery n = new Nursery(3);
    Check.same("a fern", () -> n.addFern("Lacy", 2), "Added: Lacy (2 days)");
    Check.same("another", () -> n.addFern("Boston", 1), "Added: Boston (1 days)");
    Check.same("another nursery", () -> new Nursery(1).addFern("Ivy", 0), "Added: Ivy (0 days)");
    Check.done();
  }
}
