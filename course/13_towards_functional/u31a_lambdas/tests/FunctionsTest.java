import java.util.*;

class FunctionsTest {
  public static void main(String[] args) throws Exception {
    Transformer<String, Integer> length = String::length;
    Transformer<Integer, String> stars = n -> "*".repeat(n);
    Check.same("chain(length, stars)", () -> Functions.chain(length, stars).transform("kopi"), "****");
    Check.same("chain(stars, length)", () -> Functions.chain(stars, length).transform(6), 6);
    Transformer<Integer, Integer> addTen = x -> x + 10;
    Check.same("twice(addTen)", () -> Functions.twice(addTen).transform(1), 21);
    Transformer<String, String> shout = s -> s + "!";
    Check.same("twice(twice(shout))", () -> Functions.twice(Functions.twice(shout)).transform("Hi"), "Hi!!!!");
    Check.same("MULTIPLY 6 by 7", () -> Functions.MULTIPLY.transform(6).transform(7), 42);
    Check.same("TRIPLE", () -> Functions.TRIPLE.transform(5), 15);
    Check.done();
  }
}
