class Seat {
  private char row;
  private int number;

  public Seat(char row, int number) {
    this.row = row;
    this.number = number;
  }

  @Override
  public boolean equals(Object obj) {
    if (this == obj) {
      return true;
    }
    if (obj instanceof Seat) {
      Seat seat = (Seat) obj;
      return this.row == seat.row && this.number == seat.number;
    }
    return false;
  }
}
