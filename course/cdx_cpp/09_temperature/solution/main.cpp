#include <iostream>

int main() {
  double fahrenheit = 63.0;
  double celsius = (fahrenheit - 32) / 1.8;
  std::cout << "It is " << celsius << " °C.\n";
}
