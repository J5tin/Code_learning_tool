class Temperature {
  double celsius;

  public Temperature(double celsius) {
    this.celsius = Math.max(-273.15, celsius);
  }

  public double celsius() {
    return this.celsius;
  }

  public double fahrenheit() {
    return this.celsius * 9 / 5 + 32;
  }
}
