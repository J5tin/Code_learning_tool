#include <cstdlib>
#include <ctime>
#include <iostream>

int main() {
  srand(time(NULL));
  int fortune = rand() % 5;

  if (fortune == 0) {
    std::cout << "All things are difficult before they are easy.\n";
  } else if (fortune == 1) {
    std::cout << "Someone needs a letter from you.\n";
  } else if (fortune == 2) {
    std::cout << "Your heart will skip a beat.\n";
  } else if (fortune == 3) {
    std::cout << "Do not just think. Act!\n";
  } else if (fortune == 4) {
    std::cout << "The fortune you want is in another cookie.\n";
  } else {
    std::cout << "Help! I am being held prisoner in a bakery!\n";
  }
}
