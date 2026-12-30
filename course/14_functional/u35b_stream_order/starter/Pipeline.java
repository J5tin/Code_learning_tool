import java.util.stream.Stream;

class Pipeline {
  public static void main(String[] args) {
    Stream.of(1, 2, 3).peek(x -> System.out.println("lost " + x));
    System.out.println("start");
    int sum = Stream.iterate(1, x -> x + 1)
        .peek(x -> System.out.println("see " + x))
        .filter(x -> x % 2 == 0)
        .peek(x -> System.out.println("keep " + x))
        .limit(2)
        .reduce(0, (a, b) -> a + b);
    System.out.println(sum);
    boolean found = Stream.of("a", "bb", "cc")
        .peek(s -> System.out.println(s))
        .anyMatch(s -> s.length() == 2);
    System.out.println(found);
  }
}
