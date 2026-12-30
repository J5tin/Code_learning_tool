#include <iostream>
#include <vector>

int main() {
  std::vector<int> cups = {25, 28, 40, 85, 76};
  std::vector<double> sales = {75.5, 89.25, 60.0, 102.45, 95.0};

  std::cout << cups[4] << "\n";
  std::cout << sales[4] << "\n";
  std::cout << sales[4] / cups[4] << "\n";
}
