import java.util.Scanner;

public class Weather {
  public static void main(String[] args) {
    Scanner input = new Scanner(System.in);
    int n = input.nextInt();
    int[] temps = new int[n];
    for (int i = 0; i < n; i++) {
      temps[i] = input.nextInt();
    }
    int lowest = temps[0];
    for (int temp : temps) {
      if (temp < lowest) {
        lowest = temp;
      }
    }
    System.out.println("Lowest: " + lowest);
    for (int i = n - 1; i >= 0; i--) {
      System.out.println(temps[i]);
    }
  }
}
