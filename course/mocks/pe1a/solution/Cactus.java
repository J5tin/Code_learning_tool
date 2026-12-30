class Cactus extends Plant {
  private static final int LIMIT = 30;
  private static final int DRY_ENOUGH = 10;
  private static final int COST = 2;

  public Cactus(String name, int days) {
    super(name, days, LIMIT);
  }

  @Override
  public boolean water() {
    return this.isDryFor(DRY_ENOUGH) && super.water();
  }

  @Override
  protected int rescueCost() {
    return COST;
  }
}
