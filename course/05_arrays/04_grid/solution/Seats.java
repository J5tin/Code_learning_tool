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
      for (int col = 0; col < seats[row].length; col++) {
        if (seats[row][col] == 0) {
          free++;
        }
      }
      total += free;
      System.out.println("Row " + row + ": " + free + " free");
    }
    System.out.println("Total: " + total + " free");
  }
}
