#include <iostream>

void add_bonus(int* score) {
  *score = *score + 50;
}

int main() {
  int points = 100;
  add_bonus(&points);
  std::cout << points << "\n";
}
