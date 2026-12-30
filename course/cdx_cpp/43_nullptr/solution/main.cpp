#include <iostream>

int read_or_zero(int* p) {
  if (p == nullptr) {
    return 0;
  }
  return *p;
}

int main() {
  int answer = 42;
  std::cout << read_or_zero(&answer) << "\n";
  std::cout << read_or_zero(nullptr) << "\n";
}
