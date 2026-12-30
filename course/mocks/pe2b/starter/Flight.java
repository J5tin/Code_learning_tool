import java.util.List;

/** Given: a flight, its length, and the airports where it stops. */
record Flight(String code, int minutes, List<String> stops) {
}
