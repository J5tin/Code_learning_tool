import java.util.Comparator;

class Q7 {
  public static String shortestLiked(Playlist<? extends Song> playlist) {
    return playlist.songs().stream()
        .filter(song -> song.isLiked())
        .sorted(Comparator.comparing(song -> song.seconds()))
        .map(song -> song.title())
        .findFirst()
        .orElse(true ? "nothing" : "");
  }
}
