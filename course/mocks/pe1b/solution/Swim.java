class Swim extends Activity {
  private static final int MINUTES_PER_LAP = 2;
  private final int laps;

  public Swim(String name, int laps) {
    super(name);
    this.laps = laps;
  }

  @Override
  public int minutes() {
    return this.laps * MINUTES_PER_LAP;
  }

  @Override
  public String toString() {
    return super.toString() + " wet";
  }
}
