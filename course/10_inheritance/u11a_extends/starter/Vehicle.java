class Vehicle {
  private String plate;
  private int distance = 0;

  public Vehicle(String plate) {
    this.plate = plate;
  }

  public void drive(int km) {
    this.distance += km;
  }

  public String describe() {
    return this.plate + ": " + this.distance + " km";
  }
}
