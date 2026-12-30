import java.util.HashMap;

public class Votes {
  private HashMap<String, Integer> votes = new HashMap<>();

  public void vote(String name) {
    votes.put(name, 1);
  }

  public int votesFor(String name) {
    return votes.get(name);
  }

  public String winner() {
    return "nobody";
  }
}
