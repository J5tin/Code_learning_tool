import java.util.List;

class Q2d {
  /** Pairs "A-B" of different flights that share a stop, with A before B in the list. */
  public static List<String> connections(List<Flight> flights) {
    return flights.stream()
        .flatMap(first -> flights.stream()
            .filter(second -> second != first)
            .filter(second -> second.stops().stream()
                .anyMatch(stop -> first.stops().contains(stop)))
            .map(second -> first.code() + "-" + second.code()))
        .toList();
  }
}
