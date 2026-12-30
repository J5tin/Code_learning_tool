import java.util.Scanner;

public class Drinks {
  public static void main(String[] args) {
    Scanner input = new Scanner(System.in);
    int choice = input.nextInt();
    switch (choice) {
      case 1:
        System.out.println("Kopi");
        break;
      case 2:
        System.out.println("Teh");
        break;
      case 3:
        System.out.println("Milo");
        break;
      default:
        System.out.println("Not on the menu");
    }
  }
}
