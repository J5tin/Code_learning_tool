class Taxi extends Vehicle {
  private int rate;
  private int takings = 0;

  public Taxi(String plate, int rate) {
    super(plate);
    this.rate = rate;
  }

  public int ride(int km) {
    this.drive(km);
    int fare = km * this.rate;
    this.takings += fare;
    return fare;
  }

  public int takings() {
    return this.takings;
  }
}
