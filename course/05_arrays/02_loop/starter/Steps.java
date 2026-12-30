public class Steps {
  public static void main(String[] args) {
    int[] steps = {8000, 5500, 12000, 4000, 9000};
    int total = 0;
    int good = 0;
    for (int i = 0; i <= steps.length; i++) {
      total += steps[i];
      if (steps[i] > 8000) {
        good++;
      }
    }
    System.out.println("Total: " + total);
    System.out.println("Good days: " + good);
  }
}
