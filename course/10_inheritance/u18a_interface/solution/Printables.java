interface Priced {
  int price();
}

class Meal implements Priced {
  private int dishes;

  public Meal(int dishes) {
    this.dishes = dishes;
  }

  @Override
  public int price() {
    return this.dishes * 4;
  }
}

class Haircut implements Priced {
  @Override
  public int price() {
    return 15;
  }
}

class Till {
  public static int total(Priced[] things) {
    int total = 0;
    for (Priced thing : things) {
      total += thing.price();
    }
    return total;
  }
}

class Printables {
}
