#include <cstdlib>
#include <ctime>
#include <iostream>

int main() {
  srand(time(NULL));
  int num = rand() % 2;

  if (num == 0) {
    std::cout << "Heads\n";
  } else {
    std::cout << "Tails\n";
  }
}
