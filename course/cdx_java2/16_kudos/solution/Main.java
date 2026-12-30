class Kudos {
  private String to;

  Kudos(String to) {
    this.to = to;
  }

  protected String getTo() {
    return to;
  }

  String message() {
    return "Well done, " + to + "!";
  }

  int points() {
    return 1;
  }
}

class TeamKudos extends Kudos {
  private int size;

  TeamKudos(String to, int size) {
    super(to);
    this.size = size;
  }

  @Override
  String message() {
    return "Well done, team " + getTo() + "!";
  }

  @Override
  int points() {
    return size;
  }
}

class SilentKudos extends Kudos {
  SilentKudos(String to) {
    super(to);
  }

  @Override
  String message() {
    return "";
  }
}

public class Main {
  static int sum(Kudos[] all) {
    int sum = 0;
    for (Kudos kudos : all) {
      sum += kudos.points();
    }
    return sum;
  }

  public static void main(String[] args) {
    Kudos[] all = {new Kudos("Mei"), new TeamKudos("Blue", 4), new SilentKudos("Sam")};
    for (Kudos kudos : all) {
      System.out.println(kudos.message());
    }
    System.out.println(sum(all));
  }
}
