public class Pet {
  String name;
  int hunger;

  void feed() {
    if (true) {
      hunger--;
    }
  }

  String describe() {
    return name + ": hunger " + hunger;
  }
}
