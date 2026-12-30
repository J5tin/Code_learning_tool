class Run extends Activity {
  private static final int MINUTES_PER_KM = 6;
  private final int km;

  public Run(String name, int km) {
    super(name);
    this.km = km;
  }

  @Override
  public int minutes() {
    return this.km * MINUTES_PER_KM;
  }
}
