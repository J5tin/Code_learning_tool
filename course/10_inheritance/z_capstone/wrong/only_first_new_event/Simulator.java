import java.util.ArrayList;

class Launch extends Event {
  private final int seconds;

  public Launch(int time, int seconds) {
    super(time);
    this.seconds = seconds;
  }

  @Override
  public Event[] handle() {
    return new Event[] {new Landing(this.time() + this.seconds)};
  }

  @Override
  public String toString() {
    return super.toString() + "launch";
  }
}

class Landing extends Event {
  public Landing(int time) {
    super(time);
  }

  @Override
  public Event[] handle() {
    return new Event[] {};
  }

  @Override
  public String toString() {
    return super.toString() + "landing";
  }
}

class Simulator {
  public static ArrayList<String> run(Event[] start) {
    ArrayList<Event> waiting = new ArrayList<>();
    for (Event event : start) {
      waiting.add(event);
    }
    ArrayList<String> log = new ArrayList<>();
    while (!waiting.isEmpty()) {
      Event next = waiting.get(0);
      for (Event event : waiting) {
        if (event.time() < next.time()) {
          next = event;
        }
      }
      waiting.remove(next);
      log.add(next.toString());
      for (Event event : next.handle()) {
        waiting.add(event);
        break;
      }
    }
    return log;
  }
}
