class Agent {
  String name() {
    return "Agent";
  }
}

class Spy extends Agent {
  String decode() {
    return "The package is under the bench";
  }
}

public class Main {
  // Write report here

  public static void main(String[] args) {
    System.out.println(report(new Agent()));
    System.out.println(report(new Spy()));
  }
}
