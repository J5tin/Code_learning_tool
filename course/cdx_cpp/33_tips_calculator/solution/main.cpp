#include <iostream>

void tips_menu() {
  std::cout << "Leave a tip?\n";
  std::cout << "1) 15%\n";
  std::cout << "2) 20%\n";
  std::cout << "3) 25%\n";
}

double tips_calculator(double total, int choice) {
  double rate = 0;
  if (choice == 1) {
    rate = 0.15;
  } else if (choice == 2) {
    rate = 0.20;
  } else if (choice == 3) {
    rate = 0.25;
  }
  return total + total * rate;
}

int main() {
  tips_menu();
  std::cout << "$" << tips_calculator(50, 2) << "\n";
}
