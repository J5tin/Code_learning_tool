public class Account {
  private int balance;

  public void deposit(int amount) {
    if (amount > 0) {
      balance += amount;
    }
  }

  public boolean withdraw(int amount) {
    if (amount <= 0 || amount > balance) {
      return false;
    }
    balance -= amount;
    return true;
  }

  public int getBalance() {
    return balance;
  }
}
