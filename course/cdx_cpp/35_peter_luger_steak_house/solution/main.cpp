#include <iostream>
#include <string>

class Restaurant {
public:
  std::string name;
  std::string category;
  double rating;
  std::string price;
  bool delivery;
};

int main() {
  Restaurant peter;
  peter.name = "Peter Luger Steak House";
  peter.category = "American";
  peter.rating = 4.4;
  peter.price = "$$$$";
  peter.delivery = false;

  Restaurant katz;
  katz.name = "Katz's Delicatessen";
  katz.category = "Deli";
  katz.rating = 4.5;
  katz.price = "$$";
  katz.delivery = false;

  std::cout << peter.name << ": " << peter.rating << "\n";
  std::cout << katz.name << ": " << katz.rating << "\n";
}
