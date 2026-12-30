import java.util.Scanner;

public class Ticket {
  public static void main(String[] args) {
    Scanner input = new Scanner(System.in);
    String name = input.next();
    int tickets = input.nextInt();
    double price = input.nextDouble();
    System.out.println("Name: " + name);
    System.out.println("Total: $" + tickets * price);
  }
}
