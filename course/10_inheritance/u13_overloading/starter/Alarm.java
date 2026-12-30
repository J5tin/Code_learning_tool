class Alarm {
  private int minutes; // since midnight

  public Alarm(int hour, int minute) {
    this.minutes = hour * 60 + minute;
  }

  @Override
  public String toString() {
    return String.format("%d:%02d", this.minutes / 60, this.minutes % 60);
  }
}
