class VentraCard {
  private String owner;
  private int balance;
  private int rides;
  private int fare;

  VentraCard(String owner, int fare) {
    setOwner(owner);
    this.fare = fare;
    this.balance = 0;
    this.rides = 0;
  }

  public String getOwner() {
    return owner;
  }

  public final void setOwner(String owner) {
    if (owner.isEmpty()) {
      this.owner = "Rider";
    } else {
      this.owner = owner;
    }
  }

  public int getBalance() {
    return balance;
  }

  public int getRides() {
    return rides;
  }

  public int getFare() {
    return fare;
  }

  public void addFunds(int amount) {
    if (amount > 0) {
      balance += amount;
    }
  }

  public void tap() {
    if (balance >= fare) {
      balance -= fare;
      rides++;
    } else {
      System.out.println("Not enough funds");
    }
  }
}

class UPassCard extends VentraCard {
  private String school;

  UPassCard(String owner, String school) {
    super(owner, 1);
    this.school = school;
  }
}

public class Main {
  public static void main(String[] args) {
    VentraCard card = new VentraCard("", 3);
    card.addFunds(10);
    card.addFunds(-50);
    card.tap();
    card.tap();
    card.tap();
    card.tap();
    System.out.println(card.getOwner() + ": $" + card.getBalance() + ", "
        + card.getRides() + " rides");

    UPassCard pass = new UPassCard("Jordan", "UIC");
    pass.addFunds(1);
    pass.tap();
    System.out.println(pass.getOwner() + ": $" + pass.getBalance() + ", "
        + pass.getRides() + " rides");
  }
}
