import java.util.List;

class Q2a {
  /** The codes of flights that stop at this airport, in order. */
  public static List<String> through(List<Flight> flights, String airport) {
    return flights.stream()
        .filter(flight -> flight.stops().contains(airport))
        .map(flight -> flight.code())
        .toList();
  }
}
