import java.util.ArrayList;
import java.util.List;

class Q2a {
  /** The codes of flights that stop at this airport, in order. */
  public static List<String> through(List<Flight> flights, String airport) {
    List<String> codes = new ArrayList<>();
    for (Flight flight : flights) {
      if (flight.stops().contains(airport)) {
        codes.add(flight.code());
      }
    }
    return codes;
  }
}
