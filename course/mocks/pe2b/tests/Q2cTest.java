import java.util.*;

class Q2cTest {
  public static void main(String[] args) throws Exception {
    List<Flight> flights = List.of(new Flight("SQ1", 60, List.of("SIN", "KUL")),
        new Flight("TR2", 90, List.of("KUL", "BKK")), new Flight("AK3", 45, List.of("KUL", "SIN")));
    Check.same("busiest", () -> Q2c.busiest(flights), 3);
    Check.same("different routes", () -> Q2c.busiest(List.of(new Flight("A", 1, List.of("SIN", "KUL")),
        new Flight("B", 1, List.of("BKK", "SIN")), new Flight("C", 1, List.of("PEN")),
        new Flight("D", 1, List.of()))), 2);
    Check.same("one flight", () -> Q2c.busiest(flights.subList(0, 1)), 1);
    Check.same("none", () -> Q2c.busiest(List.of()), 0);
    Check.done();
  }
}
