interface Playable {
  String play();
}

abstract class Media {
  private String title;

  public Media(String title) {
    this.title = title;
  }

  public String title() {
    return this.title;
  }

  public int minutes() { return 0; }
}

class Song extends Media implements Playable {
  private int minutes;

  public Song(String title, int minutes) {
    super(title);
    this.minutes = minutes;
  }

  @Override
  public int minutes() {
    return this.minutes;
  }

  @Override
  public String play() {
    return "Playing " + this.title();
  }
}
