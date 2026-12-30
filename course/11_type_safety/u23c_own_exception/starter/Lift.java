class Lift {
  private int limit;
  private int load = 0;

  public Lift(int limit) {
    this.limit = limit;
  }

  public boolean enter(int weight) {
    if (this.load + weight > this.limit) {
      return false;
    }
    this.load += weight;
    return true;
  }

  public int load() {
    return this.load;
  }
}
