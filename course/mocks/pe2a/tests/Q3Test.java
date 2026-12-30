import java.util.*;
class Live extends Song {
  Live(String title, int seconds) {
    super(title, seconds);
  }
}

class Q3Test {
  public static void main(String[] args) throws Exception {
    Playlist<Live> live = Playlist.of(List.of(new Live("L", 9)));
    Check.same("a playlist of a subtype", () -> Q3.liked(live).toString(), "[]");
    Song a = new Song("A", 10).like();
    Song b = new Song("B", 20);
    Song c = new Song("C", 3).like();
    Check.same("liked and trimmed", () -> Q3.liked(Playlist.of(List.of(a, b, c))).toString(), "[A+ 5, C+ 0]");
    Check.same("none", () -> Q3.liked(Playlist.of(List.of(b))).toString(), "[]");
    Check.done();
  }
}
