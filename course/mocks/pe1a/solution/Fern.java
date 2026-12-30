class Fern extends Plant {
  private static final int LIMIT = 3;
  private static final int BASE_COST = 5;

  public Fern(String name, int days) {
    super(name, days, LIMIT);
  }

  @Override
  protected int rescueCost() {
    return BASE_COST + this.daysOver();
  }
}
