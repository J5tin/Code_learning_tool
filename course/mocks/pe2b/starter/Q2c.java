import java.util.List;

class Q2c {
  /** The largest number of flights that stop at any one airport, or 0. */
  public static int busiest(List<Flight> flights) {
    int most = 0;
    for (Flight flight : flights) {
      for (String stop : flight.stops()) {
        int count = 0;
        for (Flight other : flights) {
          if (other.stops().contains(stop)) {
            count += 1;
          }
        }
        if (count > most) {
          most = count;
        }
      }
    }
    return most;
  }
}
