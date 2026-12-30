public class VendingMachine {
  private int price;
  private int stock;
  private int money;

  public VendingMachine(int price, int stock) {
    this.price = price;
    this.stock = stock;
    this.money = 0;
  }

  public void insert(int coins) {
    if (coins > 0) {
      money += coins;
    }
  }

  public boolean buy() {
    if (money < price || stock == 0) {
      return false;
    }
    money -= price;
    stock--;
    return true;
  }

  public int refund() {
    int back = money;
    money = 0;
    return back;
  }

  public int getStock() {
    return stock;
  }
}
