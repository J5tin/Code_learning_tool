import java.util.*;

class Q5Test {
  public static void main(String[] args) throws Exception {
    Playlist<Song> two = Playlist.of(List.of(new Song("A", 1), new Song("B", 2)));
    Check.same("twice", () -> Q5.repeat(two, 2).toString(), "[A 1, A 1, B 2, B 2]");
    Check.same("once", () -> Q5.repeat(two, 1).toString(), "[A 1, B 2]");
    Check.same("never", () -> Q5.repeat(two, 0).toString(), "[]");
    Check.done();
  }
}
