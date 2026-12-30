import java.util.Scanner;

public class Height {
  public static void main(String[] args) {
    Scanner input = new Scanner(System.in);
    int height = input.nextInt();
    if (height >= 120) {
      System.out.println("Enjoy the ride");
    } else {
      System.out.println("Sorry, too short");
    }
  }
}
