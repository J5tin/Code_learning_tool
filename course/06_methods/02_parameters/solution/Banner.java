public class Banner {
  public static void line(String symbol, int width) {
    for (int i = 0; i < width; i++) {
      System.out.print(symbol);
    }
    System.out.println();
  }

  public static void box(String title) {
    line("=", title.length());
    System.out.println(title);
    line("=", title.length());
  }
}
