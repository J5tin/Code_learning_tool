class Robot {
  private String name;
  private Position position;

  public Robot(String name, Position position) {
    this.name = name;
    this.position = position;
  }

  public void walk(int steps) {
    this.position.moveBy(steps, 0);
  }

  public String describe() {
    return this.name + " at " + this.position;
  }
}
