#include <iostream>
#include <string>

void ooo_message(std::string date) {
  std::cout << "Thank you for your email.\n";
  std::cout << "I am out of the office. I will be back " << "soon" << "\n";
}

int main() {
  ooo_message("17 April");
  ooo_message("next week");
}
