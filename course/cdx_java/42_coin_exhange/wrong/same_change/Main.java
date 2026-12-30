import java.util.Random;
import java.util.Scanner;

public class Main {
  static Random random = new Random();

  static void show(String name, double dollars, double rate) {
    double min = -0.03;
    double max = 0.05;
    random = new Random(1);
    double change = min + (max - min) * random.nextDouble();
    double amount = dollars * rate * (1 + change);
    System.out.println(name + ": " + amount + " (Rate change: " + change + ")");
  }

  public static void main(String[] args) {
    Scanner scanner = new Scanner(System.in);
    System.out.print("How many dollars do you have? ");
    double dollars = scanner.nextDouble();

    System.out.println("Your rates today are:");
    show("Rupees", dollars, 0.44);
    show("Gil", dollars, 54.87);
    show("Golden Coins", dollars, 2.23);
  }
}
