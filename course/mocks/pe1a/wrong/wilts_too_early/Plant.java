abstract class Plant {
  private final String name;
  private final int limit;
  private int days;

  public Plant(String name, int days, int limit) {
    this.name = name;
    this.days = days;
    this.limit = limit;
  }

  public void age() {
    this.days += 1;
  }

  /** Returns whether the plant accepted the water. */
  public boolean water() {
    this.days = 0;
    return true;
  }

  public boolean isWilted() {
    return this.daysOver() >= 0;
  }

  protected int daysOver() {
    return this.days - this.limit;
  }

  protected boolean isDryFor(int days) {
    return this.days >= days;
  }

  /** Returns the cost now: nothing for a healthy plant. */
  public int bill() {
    return this.isWilted() ? this.rescueCost() : 0;
  }

  protected abstract int rescueCost();

  @Override
  public String toString() {
    return this.name + " (" + this.days + " days)";
  }
}
