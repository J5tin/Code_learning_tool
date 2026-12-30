class Delay {
  static int work(String name) {
    System.out.println("working on " + name);
    return name.length();
  }

  static void eager(boolean needed, int value) {
    System.out.println("eager starts");
    if (needed) {
      System.out.println(value);
    }
  }

  static void pick(boolean needed, Producer<Integer> value) {
    System.out.println("pick starts");
    if (needed) {
      System.out.println(value.produce() + value.produce());
    }
  }

  public static void main(String[] args) {
    eager(false, work("A"));
    pick(false, () -> work("B"));
    pick(true, () -> work("B"));
    Lazy<Integer> lazy = Lazy.of(() -> work("C"));
    System.out.println("lazy made");
    System.out.println(lazy.get() + lazy.get());
  }
}
