import java.util.*;

class MeasureTest {
  public static void main(String[] args) throws Exception {
    Check.near("distance(0, 0, 3, 4)", () -> Measure.distance(0, 0, 3, 4), 5);
    Check.near("distance(1, 1, -2, 5)", () -> Measure.distance(1, 1, -2, 5), 5);
    Check.same("clamp(15, 0, 10)", () -> Measure.clamp(15, 0, 10), 10);
    Check.same("clamp(-3, 0, 10)", () -> Measure.clamp(-3, 0, 10), 0);
    Check.same("clamp(7, 0, 10)", () -> Measure.clamp(7, 0, 10), 7);
    Check.same("boxesNeeded(10, 4)", () -> Measure.boxesNeeded(10, 4), 3);
    Check.same("boxesNeeded(9, 4)", () -> Measure.boxesNeeded(9, 4), 3);
    Check.same("boxesNeeded(8, 4)", () -> Measure.boxesNeeded(8, 4), 2);
    Check.done();
  }
}
