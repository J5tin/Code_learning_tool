abstract class Building {
  private String name;

  Building(String name) {
    this.name = name;
  }

  abstract int floors();

  String describe() {
    return name + " has " + (name.startsWith("The") ? 40 : 2) + " floors";
  }
}

class House extends Building {
  House(String name) {
    super(name);
  }

  @Override
  int floors() {
    return 2;
  }
}

class Tower extends Building {
  Tower(String name) {
    super(name);
  }

  @Override
  int floors() {
    return 40;
  }
}

public class Main {
  public static void main(String[] args) {
    System.out.println(new House("Rose Cottage").describe());
    System.out.println(new Tower("The Needle").describe());
  }
}
