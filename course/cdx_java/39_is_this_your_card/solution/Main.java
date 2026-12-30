import java.util.Random;
import java.util.Scanner;

public class Main {
  public static void main(String[] args) {
    Scanner scanner = new Scanner(System.in);
    Random random = new Random();

    System.out.print("Think of a number between 1 and 10: ");
    int number = scanner.nextInt();

    int guess = random.nextInt(10) + 1;
    System.out.println("The computer guesses: " + guess);
    if (guess == number) {
      System.out.println("The computer guessed right!");
    } else {
      System.out.println("The computer guessed wrong!");
    }
  }
}
