import java.util.*;

class PuzzlesTest {
  public static void main(String[] args) throws Exception {
    Check.same("words", () -> Puzzles.words(List.of("mind the gap", "please", "stand back")),
        List.of("mind", "the", "gap", "please", "stand", "back"));
    Check.same("pairs(3)", () -> Puzzles.pairs(3), List.of("1-2", "1-3", "2-3"));
    Check.same("pairs(1)", () -> Puzzles.pairs(1), List.of());
    Check.same("pairs(4) has 6 pairs", () -> Puzzles.pairs(4).size(), 6);
    Check.same("collatz(6)", () -> Puzzles.collatz(6), List.of(6, 3, 10, 5, 16, 8, 4, 2, 1));
    Check.same("collatz(1)", () -> Puzzles.collatz(1), List.of(1));
    Check.done();
  }
}
