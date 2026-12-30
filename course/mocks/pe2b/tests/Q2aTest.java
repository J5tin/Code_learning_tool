import java.util.*;

class Q2aTest {
  public static void main(String[] args) throws Exception {
    List<Flight> flights = List.of(new Flight("SQ1", 60, List.of("SIN", "KUL")),
        new Flight("TR2", 90, List.of("KUL", "BKK")), new Flight("AK3", 45, List.of("PEN")));
    Check.same("through KUL", () -> Q2a.through(flights, new String("KUL")), List.of("SQ1", "TR2"));
    Check.same("through nowhere", () -> Q2a.through(flights, "LHR"), List.of());
    Check.done();
  }
}
