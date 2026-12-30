import java.util.*;

class Q4Test {
  public static void main(String[] args) throws Exception {
    Check.same("rounded down", () -> Q4.average(Playlist.of(List.of(new Song("A", 10),
        new Song("B", 21), new Song("C", 10)))), 13);
    Check.same("one song", () -> Q4.average(Playlist.of(List.of(new Song("A", 7)))), 7);
    Check.done();
  }
}
