import java.util.*;

class InfiniteListTest {
  public static void main(String[] args) throws Exception {
    InfiniteList<Integer> powers = InfiniteList.iterate(1, x -> x * 2);
    Check.same("iterate: head", () -> powers.head(), 1);
    Check.same("iterate: get(1)", () -> powers.get(1), 2);
    Check.same("iterate: get(10)", () -> powers.get(10), 1024);
    Check.same("tail().head()", () -> powers.tail().head(), 2);
    Check.same("generate", () -> InfiniteList.generate(() -> "la").get(3), "la");
    int[] made = {0};
    InfiniteList.generate(() -> made[0]++);
    Check.same("generate runs nothing yet", () -> made[0], 0);
    InfiniteList.iterate(1, x -> made[0]++);
    Check.same("iterate runs nothing yet", () -> made[0], 0);
    int[] runs = {0};
    InfiniteList<String> texts = powers.map(x -> {
      runs[0]++;
      return "<" + x + ">";
    });
    Check.same("map runs nothing yet", () -> runs[0], 0);
    Check.same("map: get(3)", () -> texts.get(3), "<8>");
    Check.same("only the element asked for was mapped", () -> runs[0], 1);
    Check.done();
  }
}
