import java.util.*;

class RobotTest {
  public static void main(String[] args) throws Exception {
    Position start = new Position(2, 3);
    Robot a = new Robot("A", start);
    Robot b = new Robot("B", start);
    a.walk(5);
    Check.same("A moved", () -> a.describe(), "A at (7, 3)");
    Check.same("B did not", () -> b.describe(), "B at (2, 3)");
    start.moveBy(100, 100);
    Check.same("moving the original changes nothing", () -> b.describe(), "B at (2, 3)");
    Check.done();
  }
}
