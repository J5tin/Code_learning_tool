#include <iostream>

int main() {
  int guess;
  int guesses = 0;
  std::cout << "Guess the number: ";
  std::cin >> guess;

  while (guess != 64) {
    if (guess < 64) {
      std::cout << "Too low. ";
    } else {
      std::cout << "Too high. ";
    }
    std::cout << "Guess again: ";
    std::cin >> guess;
    guesses++;
  }
  std::cout << "Correct! It took you " << guesses << " guesses\n";
}
