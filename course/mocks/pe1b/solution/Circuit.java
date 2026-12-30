class Circuit extends Activity {
  private final Activity first;
  private final Activity second;
  private final int rounds;

  public Circuit(String name, Activity first, Activity second, int rounds) {
    super(name);
    this.first = first;
    this.second = second;
    this.rounds = rounds;
  }

  @Override
  public int minutes() {
    return this.rounds * (this.first.minutes() + this.second.minutes());
  }

  @Override
  public String toString() {
    return super.toString() + " = " + this.rounds + " x [" + this.first + ", " + this.second + "]";
  }
}
