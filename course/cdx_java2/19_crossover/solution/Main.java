class Bird {
  private String name;

  Bird(String name) {
    this.name = name;
  }

  String getName() {
    return name;
  }
}

interface Flyable {
  String fly();
}

interface Swimmable {
  String swim();
}

class Duck extends Bird implements Flyable, Swimmable {
  Duck(String name) {
    super(name);
  }

  @Override
  public String fly() {
    return getName() + " flies";
  }

  @Override
  public String swim() {
    return getName() + " swims";
  }
}

public class Main {
  public static void main(String[] args) {
    Duck duck = new Duck("Quacky");
    System.out.println(duck.fly());
    System.out.println(duck.swim());
  }
}
