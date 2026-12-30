abstract class Event {
  private final int time;

  public Event(int time) {
    this.time = time;
  }

  public int time() {
    return this.time;
  }

  /** Do whatever this event does, and return the new events it causes. */
  public abstract Event[] handle();

  @Override
  public String toString() {
    return this.time + ": ";
  }
}
