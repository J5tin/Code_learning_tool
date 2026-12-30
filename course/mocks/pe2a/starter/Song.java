class Song {
  private String title;
  private int seconds;
  private boolean liked;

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
    this.liked = true;
    return this;
  }

  public Song trim(int seconds) {
    this.seconds = Math.max(0, this.seconds - seconds);
    return this;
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
