#include <iostream>

int main() {
  double month1;
  double month2;

  std::cout << "Enter month1: ";
  std::cin >> month1;
  std::cout << "Enter month2: ";
  std::cin >> month2;

  double change = (month2 - month1) / month1 * 100;
  std::cout << "The MoM change is " << change << "%\n";
}
