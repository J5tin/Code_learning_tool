class Seat {
  private char row;
  private int number;

  public Seat(char row, int number) {
    this.row = row;
    this.number = number;
  }

  public boolean equals(Seat seat) {
    return this.row == seat.row && this.number == seat.number;
  }
}
