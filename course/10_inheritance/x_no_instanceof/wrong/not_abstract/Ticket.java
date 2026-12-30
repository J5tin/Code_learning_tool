class Ticket {
  private final String film;

  public Ticket(String film) {
    this.film = film;
  }

  public int price() {
    return 14;
  }

  public String describe() {
    return this.film + " $" + this.price();
  }
}

class Adult extends Ticket {
  public Adult(String film) {
    super(film);
  }

  @Override
  public int price() {
    return 14;
  }
}

class Student extends Ticket {
  public Student(String film) {
    super(film);
  }

  @Override
  public int price() {
    return 8;
  }
}

class Group extends Ticket {
  private final int people;

  public Group(String film, int people) {
    super(film);
    this.people = people;
  }

  @Override
  public int price() {
    return 10 * this.people;
  }

  @Override
  public String describe() {
    return super.describe() + " for " + this.people;
  }
}

class Office {
  public static int total(Ticket[] tickets) {
    int sum = 0;
    for (Ticket ticket : tickets) {
      sum += ticket.price();
    }
    return sum;
  }
}
