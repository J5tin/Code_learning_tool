import java.util.List;

class Q6 {
  public static List<Playlist<Song>> byLength(Playlist<? extends Song> playlist) {
    return playlist.songs().stream()
        .map(song -> song.seconds())
        .distinct()
        .map(seconds -> Playlist.<Song>of(playlist.songs().stream()
            .filter(song -> song.seconds() == seconds)
            .toList()))
        .toList();
  }
}
