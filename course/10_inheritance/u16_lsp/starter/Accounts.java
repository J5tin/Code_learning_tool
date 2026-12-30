class Account {
  private int balance = 0;

  public void deposit(int amount) {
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
  @Override
  public boolean withdraw(int amount) {
    return super.withdraw(amount + 1);
  }

  public int feesOwed() {
    return 0;
  }
}

class Accounts {
}
