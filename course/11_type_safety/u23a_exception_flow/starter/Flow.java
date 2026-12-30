class Flow {
  static void risky(int n) {
    if (n == 2) {
      throw new IllegalArgumentException("two");
    }
    if (n == 3) {
      throw new IllegalStateException("three");
    }
  }

  static void test(int n) {
    try {
      risky(n);
      System.out.println("after " + n);
    } catch (IllegalArgumentException e) {
      System.out.println("caught " + e.getMessage());
    } finally {
      System.out.println("finally " + n);
    }
    System.out.println("end " + n);
  }

  public static void main(String[] args) {
    test(1);
    test(2);
    try {
      test(3);
      System.out.println("fine");
    } catch (RuntimeException e) {
      System.out.println("main caught " + e.getMessage());
    }
  }
}
