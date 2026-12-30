import java.util.Scanner;

public class Main {
  public static void main(String[] args) {
    Scanner scanner = new Scanner(System.in);

    System.out.print("I speak without a mouth and hear without ears. What am I? ");
    String answer = scanner.nextLine();

    System.out.println("You answered the following word!");
    System.out.println(answer);
    System.out.println("Congrats on getting the clue!");
  }
}
