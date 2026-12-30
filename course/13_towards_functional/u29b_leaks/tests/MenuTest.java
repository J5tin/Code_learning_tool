import java.util.*;

class MenuTest {
  public static void main(String[] args) throws Exception {
    String[] mine = {"Laksa", "Satay"};
    Menu menu = new Menu(mine);
    mine[0] = "Mud";
    Check.same("changing my array", () -> menu.toString(), "[Laksa, Satay]");
    menu.dishes()[1] = "Sand";
    Check.same("changing what dishes() gave me", () -> menu.toString(), "[Laksa, Satay]");
    Check.same("with", () -> menu.with("Rojak").toString(), "[Laksa, Satay, Rojak]");
    Check.same("the original is as before", () -> menu.dishes().length, 2);
    Check.done();
  }
}
