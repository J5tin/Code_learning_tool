import java.util.*;

class MediaTest {
  public static void main(String[] args) throws Exception {
    Media load = null; // loads Media.java, where the other classes are
    Song song = new Song("Home", 4);
    Media media = song;
    Playable playable = song;
    Check.same("title()", () -> media.title(), "Home");
    Check.same("minutes()", () -> media.minutes(), 4);
    Check.same("play()", () -> playable.play(), "Playing Home");
    Check.done();
  }
}
