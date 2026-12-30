import java.util.Scanner;

public class Fare {
  public static void main(String[] args) {
    Scanner input = new Scanner(System.in);
    int age = input.nextInt();
    int km = input.nextInt();
    if (age < 7) {
      System.out.println("Free");
    } else if (age <= 18 || age >= 60) {
      System.out.println("$1");
    } else if (km <= 10) {
      System.out.println("$2");
    } else {
      System.out.println("$3");
    }
  }
}
