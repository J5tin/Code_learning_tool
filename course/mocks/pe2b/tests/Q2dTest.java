import java.util.*;

class Q2dTest {
  public static void main(String[] args) throws Exception {
    List<Flight> flights = List.of(new Flight("SQ1", 60, List.of("SIN", "KUL")),
        new Flight("TR2", 90, List.of("KUL", "BKK")), new Flight("AK3", 45, List.of("PEN")),
        new Flight("MH4", 50, List.of("BKK", "SIN", "KUL")));
    Check.same("connections", () -> Q2d.connections(flights), List.of("SQ1-TR2", "SQ1-MH4", "TR2-MH4"));
    Check.same("none", () -> Q2d.connections(flights.subList(2, 3)), List.of());
    Check.done();
  }
}
