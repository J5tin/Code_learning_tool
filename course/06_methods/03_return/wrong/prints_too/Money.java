public class Money {
  public static double withTax(double price) {
    System.out.println(price); return price * 1.09;
  }

  public static double change(double paid, double cost) {
    return paid - cost;
  }

  public static int larger(int a, int b) {
    if (a > b) {
      return a;
    }
    return b;
  }
}
