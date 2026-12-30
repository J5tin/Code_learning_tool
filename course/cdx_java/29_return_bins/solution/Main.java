public class Main {
  public static void returnBin(String[] items) {
    System.out.println("Items to Return");
    System.out.println("---------------");
    for (int i = 0; i < items.length; i++) {
      System.out.println((i + 1) + ". " + items[i]);
    }
  }

  public static void main(String[] args) {
    String[] myItems = {"Apple Watch", "Wallet", "Laptop"};
    returnBin(myItems);
  }
}
