import java.util.Scanner;

public class Main {
  public static void main(String[] args) {
    Scanner scanner = new Scanner(System.in);
    System.out.print("Enter a sentence: ");
    String sentence = scanner.nextLine();

    int count = 0;
    if (!sentence.isBlank()) {
      count = sentence.trim().split("\\s+").length;
    }
    System.out.println("This sentence has " + count + " words!");
  }
}
