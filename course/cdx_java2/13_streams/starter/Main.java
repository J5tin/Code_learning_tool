class Track {
  private String title;
  private int streams;

  Track(String title, int streams) {
    this.title = title;
    this.streams = streams;
  }

  int pay() {
    return streams / 100;
  }
}

// Write PremiumTrack here

public class Main {
  // Write total here

  public static void main(String[] args) {
    Track[] tracks = {new Track("Intro", 5000), new PremiumTrack("Hit", 10000)};
    System.out.println(total(tracks));
  }
}
