import java.util.*;

class Q4Test {
  public static void main(String[] args) throws Exception {
    Nursery n = new Nursery(6);
    Check.same("a cactus", () -> n.addCactus("Spike", 9), "Added: Spike (9 days)");
    Check.same("too soon", () -> n.water(0), "Refused: Spike (9 days)");
    n.dayPasses();
    Check.same("dry enough", () -> n.water(0), "Watered: Spike (0 days)");
    n.addCactus("Tall", 25);
    Check.same("a long dry cactus", () -> n.water(1), "Watered: Tall (0 days)");
    Check.same("an orchid", () -> n.addOrchid("Moth", 3), "Added: Moth (3 days)");
    Check.same("watered once", () -> n.water(2), "Watered: Moth (0 days)");
    Check.same("watered twice", () -> n.water(2), "Watered: Moth (0 days) in bloom");
    Check.same("and again", () -> n.water(2), "Watered: Moth (0 days) in bloom");
    n.addCactus("Old", 30);
    Check.same("30 is not wilted", () -> n.wilted(), "");
    n.dayPasses();
    Check.same("31 is", () -> n.wilted(), "3: Old (31 days)");
    Check.same("all", () -> n.all(), "0: Spike (1 days)\n1: Tall (1 days)\n"
        + "2: Moth (1 days) in bloom\n3: Old (31 days)");
    Check.done();
  }
}
