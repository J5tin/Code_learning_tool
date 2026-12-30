import java.util.*;

class PrintablesTest {
  public static void main(String[] args) throws Exception {
    Printables load = new Printables(); // loads Printables.java, where the other classes are
    Check.same("Priced is an interface", () -> Priced.class.isInterface(), true);
    Check.same("a mixture", () -> Till.total(new Priced[] {new Meal(2), new Haircut()}), 23);
    Check.same("nothing", () -> Till.total(new Priced[] {}), 0);
    Priced gift = new Priced() {
      public int price() {
        return 100;
      }
    };
    Check.same("something new, written later", () -> Till.total(new Priced[] {gift, new Meal(1)}), 104);
    Check.done();
  }
}
