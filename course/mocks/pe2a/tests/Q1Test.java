import java.util.*;

class Q1Test {
  public static void main(String[] args) throws Exception {
    Song song = new Song("Waves", 100);
    Song liked = song.like();
    Check.same("liked", () -> liked.toString(), "Waves+ 100");
    Check.same("the first one did not change", () -> song.toString(), "Waves 100");
    Check.same("liked already", () -> liked.like() == liked, true);
    Song shorter = liked.trim(30);
    Check.same("trimmed", () -> shorter.toString(), "Waves+ 70");
    Check.same("nothing else changed", () -> liked.toString(), "Waves+ 100");
    Check.same("never below 0", () -> song.trim(500).seconds(), 0);
    Check.same("trim by 0", () -> song.trim(0) == song, true);
    Check.same("equals still compares the text", () -> new Song(new String("A"), 1)
        .equals(new Song(new String("A"), 1)), true);
    Check.same("every field is private final", () -> Arrays.stream(Song.class.getDeclaredFields())
        .allMatch(f -> (f.getModifiers() & 18) == 18), true);
    Check.done();
  }
}
