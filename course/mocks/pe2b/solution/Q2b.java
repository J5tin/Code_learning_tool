import java.util.List;

class Q2b {
  /** All the different airports, in alphabetical order, joined like "KUL, SIN, ". */
  public static String airports(List<Flight> flights) {
    return flights.stream()
        .flatMap(flight -> flight.stops().stream())
        .distinct()
        .sorted()
        .map(name -> name + ", ")
        .reduce("", (a, b) -> a + b);
  }
}
