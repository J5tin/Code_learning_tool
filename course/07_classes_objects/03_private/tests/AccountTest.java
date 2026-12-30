import java.util.*;

class AccountTest {
  public static void main(String[] args) throws Exception {
    Account account = new Account();
    account.deposit(50);
    account.deposit(-10);
    Check.same("a negative deposit is ignored", () -> account.getBalance(), 50);
    Check.same("cannot withdraw too much", () -> account.withdraw(80), false);
    Check.same("can withdraw 20", () -> account.withdraw(20), true);
    Check.same("30 is left", () -> account.getBalance(), 30);
    Check.done();
  }
}
