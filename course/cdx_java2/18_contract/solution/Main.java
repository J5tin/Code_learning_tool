interface Payable {
  int amountDue();
}

class Invoice implements Payable {
  private int hours;
  private int rate;

  Invoice(int hours, int rate) {
    this.hours = hours;
    this.rate = rate;
  }

  @Override
  public int amountDue() {
    return hours * rate;
  }
}

class Ticket implements Payable {
  private int price;

  Ticket(int price) {
    this.price = price;
  }

  @Override
  public int amountDue() {
    return price;
  }
}

public class Main {
  static int totalDue(Payable[] bills) {
    int sum = 0;
    for (Payable bill : bills) {
      sum += bill.amountDue();
    }
    return sum;
  }

  public static void main(String[] args) {
    System.out.println(totalDue(new Payable[] {new Invoice(3, 50), new Ticket(20)}));
  }
}
