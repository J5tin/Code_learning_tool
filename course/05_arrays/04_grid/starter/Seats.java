public class Seats {
  public static void main(String[] args) {
    int[][] seats = {
      {1, 0, 1, 1},
      {0, 0, 1, 0},
      {1, 1, 1, 1}
    };
    int total = 0;
    for (int row = 0; row < seats.length; row++) {
      int free = 0;
      // your inner loop goes here

      System.out.println("Row " + row + ": " + free + " free");
    }
    System.out.println("Total: " + total + " free");
  }
}
