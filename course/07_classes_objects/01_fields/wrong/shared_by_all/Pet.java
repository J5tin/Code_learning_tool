public class Pet {
  String name;
  static int hunger;

  void feed() {
    if (hunger > 0) {
      hunger--;
    }
  }

  String describe() {
    return name + ": hunger " + hunger;
  }
}
