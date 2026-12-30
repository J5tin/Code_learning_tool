import java.util.ArrayList;
import java.util.List;

class Q2b {
  /** All the different airports, in alphabetical order, joined like "KUL, SIN, ". */
  public static String airports(List<Flight> flights) {
    List<String> names = new ArrayList<>();
    for (Flight flight : flights) {
      for (String stop : flight.stops()) {
        if (!names.contains(stop)) {
          names.add(stop);
        }
      }
    }
    names.sort(null);
    String text = "";
    for (String name : names) {
      text += name + ", ";
    }
    return text;
  }
}
