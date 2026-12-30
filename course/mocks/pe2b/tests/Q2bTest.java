import java.util.*;

class Q2bTest {
  public static void main(String[] args) throws Exception {
    List<Flight> flights = List.of(new Flight("SQ1", 60, List.of("SIN", "KUL")),
        new Flight("TR2", 90, List.of("KUL", "BKK")), new Flight("AK3", 45, List.of("PEN")));
    Check.same("airports", () -> Q2b.airports(flights), "BKK, KUL, PEN, SIN, ");
    Check.same("none", () -> Q2b.airports(List.of()), "");
    Check.done();
  }
}
