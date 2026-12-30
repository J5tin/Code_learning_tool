import java.util.*;

class SeatTest {
  public static void main(String[] args) throws Exception {
    Object a = new Seat('B', 4);
    Object same = new Seat('B', 4);
    Check.same("same row and number", () -> a.equals(same), true);
    Check.same("different number", () -> a.equals(new Seat('B', 5)), false);
    Check.same("different row", () -> a.equals(new Seat('C', 4)), false);
    Check.same("not a seat", () -> a.equals("B4"), false);
    Check.same("null", () -> a.equals(null), false);
    Check.same("List.contains uses equals", () -> List.of(a).contains(same), true);
    Check.done();
  }
}
