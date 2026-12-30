import java.util.Scanner;

public class Grade {
  public static void main(String[] args) {
    Scanner input = new Scanner(System.in);
    int mark = input.nextInt();
    if (mark >= 50) {
      System.out.println("C");
    } else if (mark >= 65) {
      System.out.println("B");
    } else if (mark >= 80) {
      System.out.println("A");
    } else {
      System.out.println("F");
    }
  }
}
