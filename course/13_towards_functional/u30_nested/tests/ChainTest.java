import java.util.*;

class ChainTest {
  public static void main(String[] args) throws Exception {
    Chain<String> chain = new Chain<>();
    Check.same("empty", () -> chain.last(), null);
    chain.add("a");
    chain.add("b");
    chain.add("c");
    Check.same("first()", () -> chain.first(), "c");
    Check.same("last()", () -> chain.last(), "a");
    Check.done();
  }
}
