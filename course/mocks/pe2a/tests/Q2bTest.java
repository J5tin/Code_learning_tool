import java.util.*;
class Live extends Song {
  Live(String title, int seconds) {
    super(title, seconds);
  }
}

class Q2bTest {
  public static void main(String[] args) throws Exception {
    List<Live> shows = List.of(new Live("A", 10));
    Playlist<Song> songs = Playlist.of(shows);
    Playlist<Live> live = Playlist.of(shows);
    Transformer<Object, Live> any = o -> new Live("Any", 1);
    Playlist<Song> wider = live.map(any);
    Playlist<Song> liked = live.map(s -> s.like());
    Playlist<Live> narrower = songs.map(any);
    Check.same("a list of a subtype", () -> songs.toString(), "[A 10]");
    Check.same("a function on any Object", () -> wider.toString(), "[Any 1]");
    Check.same("from Live to Song", () -> liked.toString(), "[A+ 10]");
    Check.same("from Song to Live", () -> narrower.toString(), "[Any 1]");
    Check.done();
  }
}
