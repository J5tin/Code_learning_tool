#include <iostream>
#include <string>

void swap_names(std::string& a, std::string& b) {
  std::string kept = a;
  a = b;
  b = kept;
}

int main() {
  std::string first = "Zendaya";
  std::string second = "Tom Holland";
  swap_names(first, second);

  std::cout << first << "\n";
  std::cout << second << "\n";
}
