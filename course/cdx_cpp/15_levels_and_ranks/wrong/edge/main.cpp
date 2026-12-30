#include <iostream>

int main() {
  int level;
  std::cout << "Enter your level: ";
  std::cin >> level;

  if (level < 6) {
    std::cout << "Bronze\n";
  } else if (level <= 11) {
    std::cout << "Silver\n";
  } else if (level < 16) {
    std::cout << "Gold\n";
  } else if (level < 21) {
    std::cout << "Platinum\n";
  } else {
    std::cout << "Diamond\n";
  }
}
