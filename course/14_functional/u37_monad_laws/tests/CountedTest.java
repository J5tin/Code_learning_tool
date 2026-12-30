import java.util.*;

class CountedTest {
  public static void main(String[] args) throws Exception {
    Transformer<Integer, Counted<Integer>> f = x -> Counted.step(x + 1);
    Transformer<Integer, Counted<Integer>> g = x -> Counted.step(x * 2).flatMap(y -> Counted.step(y - 3));
    Counted<Integer> m = Counted.step(5);
    Check.same("left identity: of(5).flatMap(f) is f(5)",
        () -> Counted.of(5).flatMap(f).toString(), f.transform(5).toString());
    Check.same("right identity: m.flatMap(of) is m",
        () -> m.flatMap(x -> Counted.of(x)).toString(), m.toString());
    Check.same("associativity: both groupings agree",
        () -> m.flatMap(f).flatMap(g).toString(), m.flatMap(x -> f.transform(x).flatMap(g)).toString());
    Check.same("steps really are counted", () -> m.flatMap(f).flatMap(g).toString(), "9 in 4 steps");
    Check.done();
  }
}
