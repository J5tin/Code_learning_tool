import java.util.ArrayList;

class Launch extends Event {
  public Launch(int time, int seconds) {
    super(time);
  }

  @Override
  public Event[] handle() {
    return new Event[] {};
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
}

class Simulator {
  public static ArrayList<String> run(Event[] start) {
    return new ArrayList<>();
  }
}
