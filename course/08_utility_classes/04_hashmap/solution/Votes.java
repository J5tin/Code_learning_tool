import java.util.HashMap;

public class Votes {
  private HashMap<String, Integer> votes = new HashMap<>();

  public void vote(String name) {
    votes.put(name, votesFor(name) + 1);
  }

  public int votesFor(String name) {
    return votes.getOrDefault(name, 0);
  }

  public String winner() {
    String best = "nobody";
    for (String name : votes.keySet()) {
      if (votesFor(name) > votesFor(best)) {
        best = name;
      }
    }
    return best;
  }
}
