import java.util.*;

class AccountsTest {
  public static void main(String[] args) throws Exception {
    Accounts load = new Accounts(); // loads Accounts.java, where the other classes are
    for (Account account : new Account[] {new Account(), new FeeAccount()}) {
      String name = account.getClass().getSimpleName();
      account.deposit(100);
      Check.same(name + ": withdraw(30)", () -> account.withdraw(30), true);
      Check.same(name + ": exactly 30 lower", () -> account.balance(), 70);
      Check.same(name + ": withdraw everything", () -> account.withdraw(70), true);
      Check.same(name + ": nothing left to take", () -> account.withdraw(1), false);
    }
    FeeAccount fee = new FeeAccount();
    fee.deposit(10);
    fee.withdraw(4);
    fee.withdraw(500);
    Check.same("one fee owed", () -> fee.feesOwed(), 1);
    Check.done();
  }
}
