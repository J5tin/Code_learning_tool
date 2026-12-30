#include <iostream>
#include <string>

class WealthyFamily {
public:
  std::string name;
  int net;
  int worth;
};

int main() {
  WealthyFamily lees;
  lees.name = "The Lees";
  lees.networth = 250000000;

  std::cout << lees.name << ":\n";
  std::cout << "We are worth $" << lees.networth << "!\n";
}
