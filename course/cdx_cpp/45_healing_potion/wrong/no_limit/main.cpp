#include <iostream>
#include <string>

class Hero {
public:
  std::string name;
  int health;

  Hero(std::string n, int h) {
    name = n;
    health = h;
  }
};

void drink_potion(Hero* hero) {
  if (hero == nullptr) {
    return;
  }
  hero->health += 30;
  if (hero->health > 1000) {
    hero->health = 100;
  }
}

int main() {
  Hero hero("Aria", 60);
  drink_potion(&hero);
  std::cout << hero.health << "\n";
  drink_potion(&hero);
  std::cout << hero.health << "\n";
}
