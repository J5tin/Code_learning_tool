import java.util.*;

class Q6Test {
  public static void main(String[] args) throws Exception {
    Check.same("grouped", () -> Q6.byLength(Playlist.of(List.of(new Song("A", 700), new Song("B", 20),
        new Song("C", 700), new Song("D", 5)))).toString(), "[[A 700, C 700], [B 20], [D 5]]");
    Check.same("empty", () -> Q6.byLength(Playlist.of(List.of())).toString(), "[]");
    Check.done();
  }
}
