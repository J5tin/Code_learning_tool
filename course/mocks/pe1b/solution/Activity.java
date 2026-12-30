abstract class Activity {
  private final String name;

  public Activity(String name) {
    this.name = name;
  }

  public abstract int minutes();

  /** Returns the message for when only this much time is left. */
  public String refusal(int left) {
    return this.name + " needs " + this.minutes() + " min, but only " + left + " min are left";
  }

  @Override
  public boolean equals(Object other) {
    if (other == null || this.getClass() != other.getClass()) {
      return false;
    }
    Activity activity = (Activity) other;
    return this.name.equals(activity.name) && this.minutes() == activity.minutes();
  }

  @Override
  public int hashCode() {
    return this.name.hashCode();
  }

  @Override
  public String toString() {
    return this.name + " (" + this.minutes() + " min)";
  }
}
