import java.util.*;

class Q4Test {
  public static void main(String[] args) throws Exception {
    Activity legs = new Circuit("Legs", new Run("Park", 5), new Swim("Lanes", 10), 3);
    Check.same("minutes", () -> legs.minutes(), 150);
    Check.same("shown", () -> legs.toString(), "Legs (150 min) = 3 x [Park (30 min), Lanes (20 min) wet]");
    Activity twice = new Circuit("Day", legs, new Run("Home", 1), 2);
    Check.same("a circuit in a circuit", () -> twice.minutes(), 312);
    Check.same("shown inside", () -> twice.toString(), "Day (312 min) = 2 x [Legs (150 min) = 3 x "
        + "[Park (30 min), Lanes (20 min) wet], Home (6 min)]");
    Plan plan = new Plan(150);
    plan.add(legs);
    Check.same("in a plan", () -> plan.minutes(), 150);
    Check.done();
  }
}
