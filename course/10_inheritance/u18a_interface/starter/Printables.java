class Meal {
  private int dishes;

  public Meal(int dishes) {
    this.dishes = dishes;
  }

  public int price() {
    return this.dishes * 4;
  }
}

class Haircut {
  int price() {
    return 15;
  }
}

class Till {
}

class Printables {
}
