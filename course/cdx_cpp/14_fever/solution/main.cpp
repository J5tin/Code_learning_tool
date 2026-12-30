#include <iostream>

int main() {
  double temp;
  std::cout << "Enter a temperature: ";
  std::cin >> temp;

  if (temp >= 100) {
    std::cout << "You have a fever.\n";
  } else {
    std::cout << "You do not have a fever.\n";
  }
}
