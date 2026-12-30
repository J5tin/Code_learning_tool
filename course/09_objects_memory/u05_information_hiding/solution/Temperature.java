class Temperature {
  private double kelvin;

  public Temperature(double celsius) {
    this.kelvin = Math.max(0, celsius + 273.15);
  }

  public double celsius() {
    return this.kelvin - 273.15;
  }

  public double fahrenheit() {
    return this.celsius() * 9 / 5 + 32;
  }
}
