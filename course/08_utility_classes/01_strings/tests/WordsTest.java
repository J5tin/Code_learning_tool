import java.util.*;

class WordsTest {
  public static void main(String[] args) throws Exception {
    Check.same("isYes(\"yes\")", () -> Words.isYes("yes"), true);
    Check.same("isYes(\"YeS\")", () -> Words.isYes("YeS"), true);
    Check.same("isYes(\"no\")", () -> Words.isYes("no"), false);
    Check.same("initials(\"ada lovelace\")", () -> Words.initials("ada lovelace"), "AL");
    Check.same("initials(\"lee kuan yew\")", () -> Words.initials("lee kuan yew"), "LKY");
    Check.same("reverse(\"stop\")", () -> Words.reverse("stop"), "pots");
    Check.same("reverse of nothing", () -> Words.reverse(""), "");
    Check.done();
  }
}
