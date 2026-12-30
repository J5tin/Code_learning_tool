class Orchid extends Fern {
  private static final int BLOOMS_AFTER = 2;
  private int waterings;

  public Orchid(String name, int days) {
    super(name, days);
    this.waterings = 0;
  }

  @Override
  public boolean water() {
    this.waterings += 1;
    return super.water();
  }

  @Override
  protected int rescueCost() {
    return 2 * super.rescueCost();
  }

  @Override
  public String toString() {
    return super.toString() + (this.waterings >= BLOOMS_AFTER ? " in bloom" : "");
  }
}
