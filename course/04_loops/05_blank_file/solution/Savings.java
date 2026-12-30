import java.util.Scanner;

public class Savings {
  public static void main(String[] args) {
    Scanner input = new Scanner(System.in);
    int count = 0;
    int total = 0;
    int largest = 0;
    int n = input.nextInt();
    while (n != 0) {
      count++;
      total += n;
      if (n > largest) {
        largest = n;
      }
      n = input.nextInt();
    }
    System.out.println("Deposits: " + count);
    System.out.println("Total: " + total);
    System.out.println("Largest: " + largest);
  }
}
