#include <iostream>

int main() {
  int age;
  bool citizen;
  bool registered;
  std::cout << "Age, citizen (1 or 0), registered (1 or 0): ";
  std::cin >> age >> citizen >> registered;

  if (age < 18) {
    std::cout << "You are not old enough to vote.\n";
  } else if (!citizen && registered) {
    std::cout << "You are not eligible to vote.\n";
  } else if (!registered) {
    std::cout << "You need to register first.\n";
  } else {
    std::cout << "You can vote!\n";
  }
}
