import java.util.List;

class Playlist<T extends Song> {
  private final List<T> songs;

  private Playlist(List<T> songs) {
    this.songs = songs;
  }

  @Override
  public String toString() {
    return this.songs.toString();
  }
}
