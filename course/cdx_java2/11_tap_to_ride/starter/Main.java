// Write your two classes here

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
