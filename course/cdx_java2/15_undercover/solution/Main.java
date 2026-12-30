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
  static String report(Agent agent) {
    if (agent instanceof Spy spy) {
      return spy.decode();
    }
    return agent.name();
  }

  public static void main(String[] args) {
    System.out.println(report(new Agent()));
    System.out.println(report(new Spy()));
  }
}
