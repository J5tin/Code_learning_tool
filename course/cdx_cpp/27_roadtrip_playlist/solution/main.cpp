#include <iostream>
#include <string>
#include <vector>

int main() {
  std::vector<std::string> playlist = {
    "Porches - rangerover",
    "Mount Eerie - You Swan, Go On",
    "Pinegrove - Darkness",
    "LVL UP - Spirit Was",
    "Mitski - First Love / Late Spring"
  };

  for (std::string song : playlist) {
    std::cout << song << "\n";
  }
}
