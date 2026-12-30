import java.util.*;
class Rest extends Activity {
  Rest() {
    super("Rest");
  }

  @Override
  public int minutes() {
    return 7;
  }
}

class Q1Test {
  public static void main(String[] args) throws Exception {
    Check.same("a run", () -> new Run("Park", 5).toString(), "Park (30 min)");
    Check.same("its minutes", () -> new Run("Park", 5).minutes(), 30);
    Check.same("a swim", () -> new Swim("Lanes", 10).toString(), "Lanes (20 min) wet");
    Activity rest = new Rest();
    Check.same("a new kind", () -> rest.toString(), "Rest (7 min)");
    Check.done();
  }
}
