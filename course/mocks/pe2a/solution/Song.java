class Song {
  private final String title;
  private final int seconds;
  private final boolean liked;

  public Song(String title, int seconds) {
    this(title, seconds, false);
  }

  protected Song(String title, int seconds, boolean liked) {
    this.title = title;
    this.seconds = seconds;
    this.liked = liked;
  }

  public String title() {
    return this.title;
  }

  public int seconds() {
    return this.seconds;
  }

  public boolean isLiked() {
    return this.liked;
  }

  public Song like() {
    return this.liked ? this : new Song(this.title, this.seconds, true);
  }

  public Song trim(int seconds) {
    int left = Math.max(0, this.seconds - seconds);
    return left == this.seconds ? this : new Song(this.title, left, this.liked);
  }

  @Override
  public boolean equals(Object other) {
    return other instanceof Song song && this.title.equals(song.title)
        && this.seconds == song.seconds && this.liked == song.liked;
  }

  @Override
  public int hashCode() {
    return this.title.hashCode() + this.seconds;
  }

  @Override
  public String toString() {
    return this.title + (this.liked ? "+" : "") + " " + this.seconds;
  }
}
