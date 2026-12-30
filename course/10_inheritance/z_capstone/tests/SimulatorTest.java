import java.util.*;

class SimulatorTest {
  public static void main(String[] args) throws Exception {
    Simulator load = new Simulator(); // loads Simulator.java, where the other classes are
    Check.same("no events", () -> Simulator.run(new Event[] {}), List.of());
    Check.same("one launch", () -> Simulator.run(new Event[] {new Launch(5, 3)}),
        List.of("5: launch", "8: landing"));
    Check.same("events interleave", () -> Simulator.run(new Event[] {new Launch(4, 10), new Launch(1, 5)}),
        List.of("1: launch", "4: launch", "6: landing", "14: landing"));
    class Bell extends Event {
      Bell(int time) {
        super(time);
      }

      public Event[] handle() {
        return new Event[] {};
      }

      public String toString() {
        return super.toString() + "bell";
      }
    }
    Check.same("a new kind of event, and a tie", () -> Simulator.run(new Event[] {new Bell(3), new Launch(2, 1)}),
        List.of("2: launch", "3: bell", "3: landing"));
    class Party extends Event {
      Party(int time) {
        super(time);
      }

      public Event[] handle() {
        return new Event[] {new Bell(this.time() + 2), new Bell(this.time() + 1)};
      }

      public String toString() {
        return super.toString() + "party";
      }
    }
    Check.same("one event causing two", () -> Simulator.run(new Event[] {new Party(1)}),
        List.of("1: party", "2: bell", "3: bell"));
    Check.done();
  }
}
