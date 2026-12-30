class Media {
  String play() {
    return "Playing something";
  }
}

class Song extends Media {
  private String title;

  Song(String title) {
    this.title = title;
  }

  @Override
  String play() {
    return "Playing song " + title;
  }
}

class Podcast extends Media {
  private String title;

  Podcast(String title) {
    this.title = title;
  }

  @Override
  String play() {
    return "Playing podcast " + title;
  }
}

public class Main {
  static void playAll(Media[] queue) {
    for (int i = 0; i < queue.length; i++) {
      System.out.println((i + 1) + ". " + queue[i].play());
    }
  }

  public static void main(String[] args) {
    playAll(new Media[] {new Song("Halo"), new Podcast("Daily")});
  }
}
