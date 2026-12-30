import java.util.*;

class SurveyTest {
  public static void main(String[] args) throws Exception {
    List<String> words = List.of("laksa", "teh", "kopi", "rojak", "satay");
    Check.same("countLong", () -> Survey.countLong(words), 3L);
    Check.same("countLong of nothing", () -> Survey.countLong(List.of()), 0L);
    Check.same("squares(5)", () -> Survey.squares(5), List.of(1, 4, 9, 16, 25));
    Check.same("the order is kept", () -> Survey.squares(1000).get(999), 1000000);
    Check.done();
  }
}
