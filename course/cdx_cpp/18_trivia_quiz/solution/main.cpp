#include <iostream>
#include <string>

int main() {
  int score = 0;
  int answer1;
  int answer2;
  std::string answer3;

  std::cout << "Q1) What is the longest river?\n1) Missouri\n2) Nile\n3) Amazon\n";
  std::cin >> answer1;
  if (answer1 == 2) {
    std::cout << "Correct!\n";
    score++;
  } else {
    std::cout << "Sorry.\n";
  }

  std::cout << "Q2) How many bones are in the human body?\n1) 92\n2) 150\n3) 206\n";
  std::cin >> answer2;
  if (answer2 == 3) {
    std::cout << "Correct!\n";
    score++;
  } else {
    std::cout << "Sorry.\n";
  }

  std::cout << "Q3) What food never spoils?\n";
  std::cin >> answer3;
  if (answer3 == "honey" || answer3 == "Honey") {
    std::cout << "Correct!\n";
    score++;
  } else {
    std::cout << "Sorry.\n";
  }

  std::cout << "You got " << score << " out of 3\n";
}
