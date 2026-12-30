class Position {
  private int x;
  private int y;

  public Position(int x, int y) {
    this.x = x;
    this.y = y;
  }

  public Position copy() {
    return new Position(this.x, this.y);
  }

  public void moveBy(int dx, int dy) {
    this.x += dx;
    this.y += dy;
  }

  @Override
  public String toString() {
    return "(" + this.x + ", " + this.y + ")";
  }
}
