class Wrappers {
  static String type(Object o) {
    return "object";
  }

  static String type(int i) {
    return "int";
  }

  public static void main(String[] args) {
    Integer a = 1000;
    Integer b = 1000;
    int c = 1000;
    System.out.println(a.equals(b));
    System.out.println(a == b);
    System.out.println(a == c);
    Integer d = 100;
    Integer e = 100;
    System.out.println(d == e);
    System.out.println(type(c) + " " + type(a));
    Long big = 5L;
    System.out.println(big.equals(5));
  }
}
