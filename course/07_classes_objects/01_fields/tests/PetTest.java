import java.util.*;

class PetTest {
  public static void main(String[] args) throws Exception {
    Pet milo = new Pet();
    milo.name = "Milo";
    milo.hunger = 3;
    Pet luna = new Pet();
    luna.name = "Luna";
    luna.hunger = 1;
    Check.same("milo.describe()", () -> milo.describe(), "Milo: hunger 3");
    luna.feed();
    luna.feed();
    Check.same("luna fed twice stops at 0", () -> luna.describe(), "Luna: hunger 0");
    Check.same("milo is not affected", () -> milo.hunger, 3);
    Check.done();
  }
}
