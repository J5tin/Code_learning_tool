#include <iostream>
#include <string>

class Pet {
public:
  std::string name;
  std::string species;
  bool adopted;

  Pet(std::string n, std::string s) {
    name = n;
    species = s;
    adopted = false;
  }

  void adopt() {
    adopted = true;
  }

  std::string status() {
    if (adopted) {
      return name + " the " + species + " has a home";
    }
    return name + " the " + species + " is waiting";
  }
};

int main() {
  Pet kiko("Kiko", "cat");
  Pet bolt("Bolt", "dog");
  bolt.adopt();

  std::cout << kiko.status() << "\n";
  std::cout << bolt.status() << "\n";
}
