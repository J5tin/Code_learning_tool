abstract class Venue {
  private String name;
  private int capacity;
  private int sold;

  Venue(String name, int capacity) {
    this.name = name;
    this.capacity = capacity;
    this.sold = 0;
  }

  int getCapacity() {
    return capacity;
  }

  boolean sell(int count) {
    if (count <= 0 || count > left()) {
      return false;
    }
    sold += count;
    return true;
  }

  int left() {
    return capacity - sold;
  }

  abstract int seatPrice();

  int revenue() {
    return sold * seatPrice();
  }
}

class Club extends Venue {
  Club(String name, int capacity) {
    super(name, capacity);
  }

  @Override
  int seatPrice() {
    return 25;
  }
}

class Stadium extends Venue {
  Stadium(String name, int capacity) {
    super(name, capacity);
  }

  @Override
  int seatPrice() {
    return left() <= getCapacity() / 2 ? 80 : 60;
  }
}

public class Main {
  public static void main(String[] args) {
    Venue venue = new Stadium("The Bowl", 10);
    venue.sell(4);
    System.out.println(venue.revenue());
    venue.sell(1);
    System.out.println(venue.revenue());
  }
}
