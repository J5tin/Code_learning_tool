import java.util.Scanner;

public class Drinks {
  public static void main(String[] args) {
    Scanner input = new Scanner(System.in);
    int choice = input.nextInt();
    switch (choice) {
      case 1:
        System.out.println("Kopi");
      case 2:
        System.out.println("Teh");
      case 3:
        System.out.println("Milo");
    }
  }
}
