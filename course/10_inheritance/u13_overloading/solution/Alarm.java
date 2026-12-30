class Alarm {
  private int minutes; // since midnight

  public Alarm(int hour, int minute) {
    this.minutes = hour * 60 + minute;
  }

  public Alarm(int hour) {
    this(hour, 0);
  }

  public Alarm() {
    this(6, 45);
  }

  public void snooze(int minutes) {
    this.minutes = (this.minutes + minutes) % (24 * 60);
  }

  public void snooze() {
    this.snooze(5);
  }

  @Override
  public String toString() {
    return String.format("%d:%02d", this.minutes / 60, this.minutes % 60);
  }
}
