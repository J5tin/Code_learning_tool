#include <iostream>
#include <vector>

int main() {
  std::vector<int> num = {2, 4, 3, 6, 1, 9, 8, 0, 8, 5, 7, 3, 3};
  int sum = 0;
  int product = 0;

  for (int n : num) {
    if (n % 2 == 0) {
      sum += n;
    } else {
      product *= n;
    }
  }

  std::cout << sum << "\n";
  std::cout << product << "\n";
}
