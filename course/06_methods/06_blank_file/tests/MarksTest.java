import java.util.*;

class MarksTest {
  public static void main(String[] args) throws Exception {
    Check.near("average of 70, 75", () -> Marks.average(new int[] {70, 75}), 72.5);
    Check.near("average of nothing", () -> Marks.average(new int[] {}), 0.0);
    Check.same("passed(50)", () -> Marks.passed(50), true);
    Check.same("passed(49)", () -> Marks.passed(49), false);
    Check.same("countPasses", () -> Marks.countPasses(new int[] {50, 20, 90}), 2);
    Check.same("report", () -> Marks.report(new int[] {50, 40, 90}), "2 of 3 passed, average 60.0");
    Check.done();
  }
}
