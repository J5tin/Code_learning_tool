class Hero {
  private String name;
  private int health;

  Hero(String name, int health) {
    this.name = name;
    setHealth(health);
  }

  public String getName() {
    return name;
  }

  public int getHealth() {
    return health;
  }

  public final void setHealth(int health) {
    this.health = Math.max(0, Math.min(100, health));
  }
}

class Healer extends Hero {
  Healer(String name, int health) {
    super(name, health);
  }

  public void heal(Hero ally) {
    ally.setHealth(ally.getHealth() + 30);
  }
}

public class Main {
  public static void main(String[] args) {
    Healer mira = new Healer("Mira", 90);
    Hero bram = new Hero("Bram", 85);
    mira.heal(bram);
    System.out.println(bram.getName() + ": " + bram.getHealth());
  }
}
