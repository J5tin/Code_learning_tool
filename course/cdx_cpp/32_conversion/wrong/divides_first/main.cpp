#include <iostream>

int temp_conversion(int number) {
  return 5 / 9 * (number - 32);
}

int main() {
  std::cout << temp_conversion(100) << "\n";
}
