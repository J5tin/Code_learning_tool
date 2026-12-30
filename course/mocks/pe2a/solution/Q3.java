class Q3 {
  public static Playlist<Song> liked(Playlist<? extends Song> playlist) {
    return Playlist.of(playlist.songs().stream()
        .filter(song -> song.isLiked())
        .map(song -> song.trim(5))
        .toList());
  }
}
