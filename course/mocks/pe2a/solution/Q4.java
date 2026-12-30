class Q4 {
  public static int average(Playlist<? extends Song> playlist) {
    return playlist.songs().stream().map(song -> song.seconds()).reduce(0, (a, b) -> a + b)
        / playlist.songs().size();
  }
}
