#include <iostream>
#include <string>
#include <vector>

int main() {
  std::vector<std::string> cart = {"pizza", "salad", "cola"};
  cart.push_back("sauce");
  // cart.pop_back()
  std::cout << cart[0] << "\n";
  std::cout << cart[1] << "\n";
  std::cout << cart[2] << "\n";
  std::cout << cart.size() << "\n";
}
