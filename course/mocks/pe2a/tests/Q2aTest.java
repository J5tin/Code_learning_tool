import java.util.*;

class Q2aTest {
  public static void main(String[] args) throws Exception {
    List<Song> songs = new ArrayList<>(List.of(new Song("A", 10), new Song("B", 20)));
    Playlist<Song> list = Playlist.of(songs);
    Check.same("songs", () -> list.songs(), List.of(new Song("A", 10), new Song("B", 20)));
    Transformer<Song, Song> like = s -> s.like();
    Check.same("map", () -> list.map(like).toString(), "[A+ 10, B+ 20]");
    Check.same("the first list did not change", () -> list.toString(), "[A 10, B 20]");
    songs.clear();
    Check.same("it kept its own copy", () -> list.toString(), "[A 10, B 20]");
    Check.same("identity law", () -> list.map(s -> s).toString(), list.toString());
    Check.done();
  }
}
