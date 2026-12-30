#include <iostream>
#include <string>
#include <vector>

class Task {
public:
  std::string title;
  bool done;

  Task(std::string t) {
    title = t;
    done = false;
  }
};

void finish(std::vector<Task>& tasks, std::string title) {
  for (Task& task : tasks) {
    if (task.title == title) {
      task.done = true;
    }
  }
}

int count_open(const std::vector<Task>& tasks) {
  int count = 0;
  for (const Task& task : tasks) {
    if (!task.done) {
      count++;
    }
  }
  return count;
}

int main() {
  std::vector<Task> tasks;
  tasks.push_back(Task("Learn C++"));
  tasks.push_back(Task("Go climbing"));
  tasks.push_back(Task("Call mum"));

  finish(tasks, "Learn C++");
  std::cout << count_open(tasks) << "\n";
}
