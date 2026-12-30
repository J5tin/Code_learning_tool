import java.util.*;

class Q3Test {
  public static void main(String[] args) throws Exception {
    Plan plan = new Plan(60);
    Check.same("empty", () -> plan.toString(), "0/60 min");
    plan.add(new Run("Park", 5));
    plan.add(new Swim("Lanes", 10));
    Check.same("two", () -> plan.toString(), "50/60 min\n- Park (30 min)\n- Lanes (20 min) wet");
    Check.done();
  }
}
