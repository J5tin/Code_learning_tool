public class Queue {
  public static void main(String[] args) {
    int total = 0;
    for (int i = 1; i <= 10; i++) {
      if (i % 2 == 0) {
        continue;
      }
      if (i == 7) {
        break;
      }
      total += i;
      System.out.println("i = " + i);
    }
    System.out.println("total = " + total);
  }
}
