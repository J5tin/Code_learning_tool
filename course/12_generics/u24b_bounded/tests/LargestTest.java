import java.util.*;

class LargestTest {
  public static void main(String[] args) throws Exception {
    Integer number = Largest.largest(new Integer[] {3, 9, 4});
    String word = Largest.largest(new String[] {"kopi", "teh", "milo"});
    Check.same("numbers", () -> number, 9);
    Check.same("words", () -> word, "teh");
    Check.same("nothing", () -> Largest.largest(new Double[] {}), null);
    Check.done();
  }
}
