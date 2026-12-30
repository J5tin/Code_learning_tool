class Pet {
  String name;
  int hunger;

  Pet(String name) {
    this.name = name;
    this.hunger = 5;
  }

  void feed() {
    if (hunger > -9) {
      hunger--;
    }
  }

  void play() {
    hunger++;
  }

  String status() {
    return name + " has hunger " + hunger;
  }
}

public class Main {
  public static void main(String[] args) {
    Pet pet = new Pet("Mochi");
    pet.feed();
    pet.play();
    System.out.println(pet.status());
  }
}
