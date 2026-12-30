class Order {
  String orderName;
  String drinkName;
  double price;
  boolean isHot;
  char size;
  boolean toGo;

  Order(String orderName, String drinkName, double price, boolean isHot, char size,
      boolean toGo) {
    this.orderName = orderName;
    this.drinkName = drinkName;
    this.price = price;
    this.isHot = isHot;
    this.size = size;
    this.toGo = isHot;
  }
}

public class Main {
  static void show(Order order) {
    System.out.println("Order for " + order.orderName + ": " + order.drinkName
        + ", size " + order.size + ", hot? " + order.isHot);
  }

  public static void main(String[] args) {
    show(new Order("Elliot", "iced matcha", 6.99, false, 'M', false));
    show(new Order("Kate", "espresso", 4.99, true, 'S', true));
    show(new Order("Allison", "iced mocha", 7.99, false, 'L', true));
  }
}
