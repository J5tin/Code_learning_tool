import java.util.*;

class LiftTest {
  public static void main(String[] args) throws Exception {
    Check.same("enter returns nothing",
        () -> Lift.class.getDeclaredMethod("enter", int.class).getReturnType(), void.class);
    Lift lift = new Lift(200);
    lift.enter(150);
    Check.fails("too heavy", OverweightException.class, () -> lift.enter(62));
    Check.same("a refused person adds no weight", () -> lift.load(), 150);
    Check.same("the message", () -> {
      try {
        lift.enter(62);
        return "nothing thrown";
      } catch (OverweightException e) {
        return e.getMessage();
      }
    }, "12 kg over");
    lift.enter(50);
    Check.same("exactly the limit is fine", () -> lift.load(), 200);
    Lift other = new Lift(100);
    Check.same("tryAll skips and carries on", () -> other.tryAll(new int[] {60, 70, 40, 1}), 2);
    Check.done();
  }
}
