import java.util.List;

class Playlist<T extends Song> {
  private final List<T> songs;

  private Playlist(List<T> songs) {
    this.songs = songs;
  }

  public static <T extends Song> Playlist<T> of(List<? extends T> songs) {
    return new Playlist<>(java.util.Collections.unmodifiableList(songs));
  }

  public List<T> songs() {
    return this.songs;
  }

  public <R extends Song> Playlist<R> map(Transformer<? super T, ? extends R> fn) {
    return new Playlist<>(this.songs.stream().<R>map(song -> fn.transform(song)).toList());
  }

  @Override
  public String toString() {
    return this.songs.toString();
  }
}
