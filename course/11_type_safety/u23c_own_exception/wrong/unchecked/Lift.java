class OverweightException extends RuntimeException {
  public OverweightException(String message) {
    super(message);
  }
}

class Lift {
  private int limit;
  private int load = 0;

  public Lift(int limit) {
    this.limit = limit;
  }

  public void enter(int weight) throws OverweightException {
    int excess = this.load + weight - this.limit;
    if (excess > 0) {
      throw new OverweightException(excess + " kg over");
    }
    this.load += weight;
  }

  public int tryAll(int[] weights) {
    int entered = 0;
    for (int weight : weights) {
      try {
        this.enter(weight);
        entered++;
      } catch (OverweightException e) {
        System.out.println("Skipped: " + e.getMessage());
      }
    }
    return entered;
  }

  public int load() {
    return this.load;
  }
}
