abstract class Ticket {
  private String event;

  Ticket(String event) {
    this.event = event;
  }

  abstract int price();

  String label() {
    return event + ": $" + price();
  }
}

interface Refundable {
  int refund();
}

class StandardTicket extends Ticket {
  StandardTicket(String event) {
    super(event);
  }

  @Override
  int price() {
    return 30;
  }
}

class VipTicket extends Ticket implements Refundable {
  VipTicket(String event) {
    super(event);
  }

  @Override
  int price() {
    return 100;
  }

  @Override
  public int refund() {
    return price() / 2;
  }
}

public class Main {
  static int refunds(Ticket[] tickets) {
    int sum = 0;
    for (Ticket ticket : tickets) {
      if (ticket instanceof Refundable refundable) {
        sum += refundable.refund();
      }
    }
    return sum;
  }

  public static void main(String[] args) {
    Ticket[] tickets = {new StandardTicket("Jazz Night"), new VipTicket("Jazz Night")};
    for (Ticket ticket : tickets) {
      System.out.println(ticket.label());
    }
    System.out.println(refunds(tickets));
  }
}
