#include <iostream>
#include <string>

class BankAccount {
public:
  std::string name;
  int account_id;
  std::string account_type;
  double balance;

  double deposit(double x) {
    balance += x;
    return balance;
  }

  double withdraw(double x) {
    balance -= x;
    return balance;
  }

  void display_balance() {
    std::cout << "The balance is $" << balance << "\n";
  }
};

int main() {
  BankAccount account;
  account.name = "Mei Lin";
  account.account_id = 10001;
  account.account_type = "Checking";
  account.balance = 100.5;

  account.deposit(96);
  account.withdraw(25);
  account.display_balance();
}
