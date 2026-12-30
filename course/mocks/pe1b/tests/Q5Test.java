import java.util.*;

class Q5Test {
  public static void main(String[] args) throws Exception {
    Plan plan = new Plan(100);
    Check.same("an empty plan", () -> plan.has(new Run("Park", 5)), false);
    plan.add(new Run("Park", 5));
    plan.add(new Swim("Lanes", 10));
    Check.same("a later one", () -> plan.has(new Swim("Lanes", 10)), true);
    Activity legs = new Circuit("Legs", new Run("A", 1), new Swim("B", 2), 2);
    Check.same("equal circuits", () -> legs.equals(
        new Circuit("Legs", new Run("A", 1), new Swim("B", 2), 2)), true);
    Check.same("a circuit is not a run", () -> legs.equals(new Run("Legs", 0)), false);
    Check.same("an equal one", () -> plan.has(new Run(new String("Park"), 5)), true);
    Check.same("other minutes", () -> plan.has(new Run("Park", 6)), false);
    Check.same("other name", () -> plan.has(new Run("City", 5)), false);
    Check.same("other class", () -> plan.has(new Swim("Park", 15)), false);
    Check.same("null", () -> new Run("Park", 5).equals(null), false);
    Check.same("not an activity", () -> new Run("Park", 5).equals("Park"), false);
    Check.same("equal hash codes", () -> new Run("A", 2).hashCode() == new Run("A", 2).hashCode(), true);
    Check.done();
  }
}
