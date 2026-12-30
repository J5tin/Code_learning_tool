class Song {
  String title;
  String artist;

  void play() {
    System.out.println("Now playing a song...");
  }
}

class FeaturedSong extends Song {
  String playlist;

  @Override
  void play() {
    System.out.println("Now playing: " + title + " by " + artist + " from " + playlist);
  }
}

public class Main {
  public static void main(String[] args) {
    FeaturedSong hit = new FeaturedSong();
    hit.title = "Espresso";
    hit.artist = "Sabrina Carpenter";
    hit.playlist = "Today's Top Hits";
    hit.play();
  }
}
