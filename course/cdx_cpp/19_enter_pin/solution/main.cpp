#include <iostream>

int main() {
  int pin;
  std::cout << "Enter your PIN: ";
  std::cin >> pin;

  while (pin != 1234) {
    std::cout << "Incorrect PIN. Try again: ";
    std::cin >> pin;
  }
  std::cout << "PIN accepted!\n";
}
