import java.util.*;

class Q2Test {
  public static void main(String[] args) throws Exception {
    Plan plan = new Plan(60);
    Check.same("empty", () -> plan.minutes(), 0);
    plan.add(new Run("Park", 5));
    Check.fails("too long", TooLongException.class, () -> plan.add(new Run("City", 6)));
    Check.same("nothing changed", () -> plan.minutes(), 30);
    Check.same("the message", () -> {
      try {
        plan.add(new Swim("Lanes", 16));
        return "no exception";
      } catch (TooLongException e) {
        return e.getMessage();
      }
    }, "Lanes needs 32 min, but only 30 min are left");
    Check.prints("an exact fit", () -> plan.add(new Swim("Lanes", 15)), "");
    Check.same("full", () -> plan.minutes(), 60);
    Check.done();
  }
}
