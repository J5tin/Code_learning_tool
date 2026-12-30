#include <iostream>

int temp_conversion(int number) {
  return (number - 32) * 5 / 9;
}

int main() {
  std::cout << temp_conversion(100) << "\n";
}
