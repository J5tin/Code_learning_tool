class Account {
  private int balance = 0;

  public final void deposit(int amount) {
    this.balance += amount;
  }

  /** On success the balance is exactly amount lower. */
  public boolean withdraw(int amount) {
    if (amount > this.balance) {
      return false;
    }
    this.balance -= amount;
    return true;
  }

  public int balance() {
    return this.balance;
  }
}

class FeeAccount extends Account {
  private int fees = 0;

  @Override
  public boolean withdraw(int amount) {
    if (!super.withdraw(amount)) {
      return false;
    }
    this.fees++;
    return true;
  }

  public int feesOwed() {
    return this.fees;
  }
}

class Accounts {
}
