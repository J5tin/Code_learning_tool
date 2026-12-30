public class Pet {
  String name;
  int hunger;

  void feed() {
    if (hunger > 0) {
      hunger--;
    }
  }

  String describe() {
    return name + ": hunger " + hunger;
  }
}
