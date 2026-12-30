import java.util.stream.Stream;

class Q5 {
  public static Playlist<Song> repeat(Playlist<? extends Song> playlist, int n) {
    return Playlist.of(playlist.songs().stream()
        .flatMap(song -> Stream.generate(() -> song).limit(n))
        .toList());
  }
}
