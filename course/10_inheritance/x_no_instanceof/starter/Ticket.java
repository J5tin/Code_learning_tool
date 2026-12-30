class Ticket {
  final String film;
  int people = 1;

  Ticket(String film) {
    this.film = film;
  }

  String describe() {
    if (this instanceof Group) {
      return this.film + " $" + Office.priceOf(this) + " for " + this.people;
    }
    return this.film + " $" + Office.priceOf(this);
  }
}

class Adult extends Ticket {
  Adult(String film) {
    super(film);
  }
}

class Student extends Ticket {
  Student(String film) {
    super(film);
  }
}

class Group extends Ticket {
  Group(String film, int people) {
    super(film);
    this.people = people;
  }
}

class Office {
  static int priceOf(Ticket ticket) {
    if (ticket instanceof Student) {
      return 8;
    } else if (ticket instanceof Group) {
      return 10 * ticket.people;
    } else {
      return 14;
    }
  }

  static int total(Ticket[] tickets) {
    int sum = 0;
    for (Ticket ticket : tickets) {
      sum += priceOf(ticket);
    }
    return sum;
  }
}
