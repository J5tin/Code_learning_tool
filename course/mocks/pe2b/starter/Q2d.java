import java.util.ArrayList;
import java.util.List;

class Q2d {
  /** Pairs "A-B" of different flights that share a stop, with A before B in the list. */
  public static List<String> connections(List<Flight> flights) {
    List<String> pairs = new ArrayList<>();
    for (int i = 0; i < flights.size(); i += 1) {
      for (int j = i + 1; j < flights.size(); j += 1) {
        boolean shared = false;
        for (String stop : flights.get(i).stops()) {
          if (flights.get(j).stops().contains(stop)) {
            shared = true;
          }
        }
        if (shared) {
          pairs.add(flights.get(i).code() + "-" + flights.get(j).code());
        }
      }
    }
    return pairs;
  }
}
