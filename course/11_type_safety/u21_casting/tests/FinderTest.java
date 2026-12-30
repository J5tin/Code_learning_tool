import java.util.*;

class FinderTest {
  public static void main(String[] args) throws Exception {
    Check.same("only text", () -> Finder.totalText(new Object[] {"ab", "cde"}), 5);
    Check.same("a mixture", () -> Finder.totalText(new Object[] {"ab", 12345, true, "c"}), 3);
    Check.same("null", () -> Finder.totalText(new Object[] {null, "abc"}), 3);
    Check.same("nothing", () -> Finder.totalText(new Object[] {}), 0);
    Check.done();
  }
}
