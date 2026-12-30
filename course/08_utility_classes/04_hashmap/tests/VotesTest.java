import java.util.*;

class VotesTest {
  public static void main(String[] args) throws Exception {
    Votes votes = new Votes();
    Check.same("no votes yet", () -> votes.winner(), "nobody");
    Check.same("votesFor someone unknown", () -> votes.votesFor("Zoe"), 0);
    for (String name : new String[] {"Mei", "Ravi", "Ravi", "Aisha", "Ravi", "Mei"}) {
      votes.vote(name);
    }
    Check.same("votesFor(\"Mei\")", () -> votes.votesFor("Mei"), 2);
    Check.same("votesFor(\"Ravi\")", () -> votes.votesFor("Ravi"), 3);
    Check.same("winner()", () -> votes.winner(), "Ravi");
    Check.done();
  }
}
