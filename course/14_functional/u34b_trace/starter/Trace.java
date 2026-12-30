class Trace {
  static int next(int x) {
    System.out.println("next " + x);
    return x + 1;
  }

  static int ten(int x) {
    System.out.println("ten " + x);
    return x * 10;
  }

  public static void main(String[] args) {
    InfiniteList<Integer> numbers = InfiniteList.iterate(1, x -> next(x));
    System.out.println("made");
    System.out.println(numbers.get(2));
    System.out.println(numbers.get(2));
    InfiniteList<Integer> tens = numbers.map(x -> ten(x));
    System.out.println(tens.head());
    System.out.println(tens.get(1));
  }
}
