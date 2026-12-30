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

class PremiumTrack extends Track {
  PremiumTrack(String title, int streams) {
    super(title, streams);
  }

  @Override
  int pay() {
    return 2 * super.pay();
  }
}

public class Main {
  static int total(Track[] tracks) {
    int sum = 0;
    for (Track track : tracks) {
      sum += track.pay();
    }
    return sum;
  }

  public static void main(String[] args) {
    Track[] tracks = {new Track("Intro", 5000), new PremiumTrack("Hit", 10000)};
    System.out.println(total(tracks));
  }
}
