class Phone {
  private int battery;

  public Phone(int battery) {
    this.battery = battery;
  }

  public boolean playVideo() {
    if (this.battery < 10) {
      return false;
    }
    this.battery -= 10;
    return true;
  }

  public void charge(int amount) {
    this.battery = this.battery + amount;
  }

  public boolean isLow() {
    return this.battery < 20;
  }
}
