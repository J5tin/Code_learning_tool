class Product {
  String name;
  double price;

  Product(String name, double price) {
    this.name = name;
    this.price = price;
  }
}

public class Main {
  public static void main(String[] args) {
    Product first = new Product("T-Shirt", 44.99);
    Product second = new Product("Jeans", 69.99);

    System.out.println("PRODUCT 1: " + first.name);
    System.out.println("PRODUCT 2: " + second.name);
  }
}
