import java.util.*;

class Q7Test {
  public static void main(String[] args) throws Exception {
    Song a = new Song("A", 30).like();
    Song b = new Song("B", 1);
    Song c = new Song("C", 20).like();
    Song d = new Song("D", 20).like();
    Check.same("the first of the shortest", () -> Q7.shortestLiked(Playlist.of(List.of(a, b, c, d))), "C");
    Check.same("none liked", () -> Q7.shortestLiked(Playlist.of(List.of(b))), "nothing");
    Check.done();
  }
}
