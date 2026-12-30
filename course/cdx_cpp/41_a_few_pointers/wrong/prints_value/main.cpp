#include <iostream>

int main() {
  double price = 4.5;
  double* pointer = &price;

  std::cout << *pointer << "\n";
  std::cout << &price << "\n";
}
