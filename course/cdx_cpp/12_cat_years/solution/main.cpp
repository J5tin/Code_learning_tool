#include <iostream>

int main() {
  int catAge;
  std::cout << "Enter your cat's age: ";
  std::cin >> catAge;

  int humanYears = (catAge - 2) * 4 + 24;
  std::cout << "Your cat is " << humanYears << " years old in human years.\n";
}
