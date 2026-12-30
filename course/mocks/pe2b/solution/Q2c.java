import java.util.List;

class Q2c {
  /** The largest number of flights that stop at any one airport, or 0. */
  public static int busiest(List<Flight> flights) {
    return flights.stream()
        .flatMap(flight -> flight.stops().stream())
        .map(stop -> (int) flights.stream()
            .filter(flight -> flight.stops().contains(stop))
            .count())
        .reduce(0, (a, b) -> Math.max(a, b));
  }
}
