import java.util.*;

class FractionTest {
  public static void main(String[] args) throws Exception {
    Check.same("1/2", () -> "" + new Fraction(1, 2), "1/2");
    Check.same("3/1", () -> "" + new Fraction(3, 1), "3");
    Check.same("inside a list", () -> List.of(new Fraction(1, 3)).toString(), "[1/3]");
    Check.done();
  }
}
