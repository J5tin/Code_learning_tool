class Media {
  String play() {
    return "Playing something";
  }
}

// Write your classes here

public class Main {
  // Write playAll here

  public static void main(String[] args) {
    playAll(new Media[] {new Song("Halo"), new Podcast("Daily")});
  }
}
