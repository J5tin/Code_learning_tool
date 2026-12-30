class Song {
  String title;
  String artist;

  void play() {
    System.out.println("Now playing a song...");
  }
}

class FeaturedSong extends Song {
  String playlist;

  // Write your method here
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
