import java.util.Scanner;

public class Table {
  public static void main(String[] args) {
    Scanner input = new Scanner(System.in);
    int n = input.nextInt();
    int sum = 0;
    for (int i = 1; i <= 5; i++) {
      System.out.println(n + " x " + i + " = " + n * i);
      sum += n * i;
    }
    System.out.println("Sum: " + sum);
  }
}
