class Plan {
  private static final int MOST = 20;
  private final int limit;
  private final Activity[] activities;
  private int count;

  public Plan(int limit) {
    this.limit = limit;
    this.activities = new Activity[MOST];
    this.count = 0;
  }

  public void add(Activity activity) throws TooLongException {
    int left = this.limit - this.minutes();
    if (activity.minutes() >= left) {
      throw new TooLongException(activity.refusal(left));
    }
    this.activities[this.count] = activity;
    this.count += 1;
  }

  public int minutes() {
    int sum = 0;
    for (int i = 0; i < this.count; i += 1) {
      sum += this.activities[i].minutes();
    }
    return sum;
  }

  public boolean has(Activity activity) {
    for (int i = 0; i < this.count; i += 1) {
      if (this.activities[i].equals(activity)) {
        return true;
      }
    }
    return false;
  }

  @Override
  public String toString() {
    String text = this.minutes() + "/" + this.limit + " min";
    for (int i = 0; i < this.count; i += 1) {
      text += "\n- " + this.activities[i];
    }
    return text;
  }
}
