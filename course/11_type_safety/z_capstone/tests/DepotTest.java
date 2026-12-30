import java.util.*;

class DepotTest {
  public static void main(String[] args) throws Exception {
    Depot depot = new Depot(20);
    depot.store(new Letter());
    depot.store(new Vase());
    depot.store(new Crate(10));
    Check.same("weight", () -> depot.weight(), 16);
    Check.fails("too much", DepotFullException.class, () -> depot.store(new Crate(5)));
    Check.same("nothing was stored", () -> depot.weight(), 16);
    depot.store(new Crate(4));
    Check.same("exactly full", () -> depot.weight(), 20);
    Check.same("warnings", () -> depot.warnings(), List.of("Do not drop"));
    Check.fails("a crate of weight 0", IllegalArgumentException.class, () -> new Crate(0));
    class Eggs implements Parcel, Fragile {
      public int weight() {
        return 0;
      }

      public String warning() {
        return "Eggs";
      }
    }
    Parcel feather = () -> 0;
    depot.store(feather);
    Check.same("other parcels work too", () -> depot.warnings().size(), 1);
    depot.store(new Eggs());
    Check.same("other fragile parcels too", () -> depot.warnings(), List.of("Do not drop", "Eggs"));
    Check.done();
  }
}
