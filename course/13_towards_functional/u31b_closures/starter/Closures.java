class Closures {
  static int scale = 10;

  static Transformer<Integer, Integer> adder(int n) {
    System.out.println("made " + n);
    return x -> {
      System.out.println("called " + n);
      return x + n;
    };
  }

  public static void main(String[] args) {
    Transformer<Integer, Integer> addTwo = adder(2);
    Transformer<Integer, Integer> addFive = adder(5);
    System.out.println(addTwo.transform(1));
    System.out.println(addFive.transform(addTwo.transform(0)));
    Transformer<Integer, Integer> times = x -> x * scale;
    System.out.println(times.transform(3));
    scale = 100;
    System.out.println(times.transform(3));
  }
}
