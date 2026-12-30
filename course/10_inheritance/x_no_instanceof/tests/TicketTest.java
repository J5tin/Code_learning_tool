import java.util.*;
class Vip extends Ticket {
  Vip(String film) {
    super(film);
  }

  @Override
  public int price() {
    return 50;
  }
}

class TicketTest {
  public static void main(String[] args) throws Exception {
    Check.same("an adult", () -> new Adult("Dune").describe(), "Dune $14");
    Check.same("a student", () -> new Student("Emma").describe(), "Emma $8");
    Check.same("a group", () -> new Group("Heat", 4).describe(), "Heat $40 for 4");
    Ticket[] all = {new Adult("Dune"), new Student("Emma"), new Group("Heat", 4)};
    Check.same("the total", () -> Office.total(all), 62);
    Check.same("a new kind of ticket", () -> new Vip("Up").describe(), "Up $50");
    Check.same("its price counts too", () -> Office.total(new Ticket[] {new Vip("Up"), all[1]}), 58);
    Check.same("a group of one", () -> new Group("Up", 1).describe(), "Up $10 for 1");
    Check.same("a large group", () -> Office.total(new Ticket[] {new Group("Up", 25)}), 250);
    Check.same("Ticket and its price() are abstract", () ->
        java.lang.reflect.Modifier.isAbstract(Ticket.class.getModifiers())
        && java.lang.reflect.Modifier.isAbstract(Ticket.class.getDeclaredMethod("price").getModifiers()),
        true);
    Check.same("no tickets", () -> Office.total(new Ticket[] {}), 0);
    Check.done();
  }
}
