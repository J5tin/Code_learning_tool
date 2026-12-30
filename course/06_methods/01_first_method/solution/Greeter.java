public class Greeter {
  public static void main(String[] args) {
    greetTwice();
  }

  public static void wave() {
    System.out.println("Hello there!");
  }

  public static void greetTwice() {
    wave();
    wave();
  }
}
