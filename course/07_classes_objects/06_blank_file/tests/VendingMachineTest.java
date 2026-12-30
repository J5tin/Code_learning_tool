import java.util.*;

class VendingMachineTest {
  public static void main(String[] args) throws Exception {
    Check.privateFields(VendingMachine.class);
    VendingMachine machine = new VendingMachine(3, 1);
    Check.same("no money, no drink", () -> machine.buy(), false);
    Check.same("stock is unchanged", () -> machine.getStock(), 1);
    machine.insert(5);
    machine.insert(-4);
    machine.insert(2);
    Check.same("buy with 7", () -> machine.buy(), true);
    Check.same("sold out", () -> machine.buy(), false);
    Check.same("stock is 0", () -> machine.getStock(), 0);
    Check.same("4 comes back", () -> machine.refund(), 4);
    Check.same("a second refund gives 0", () -> machine.refund(), 0);
    Check.done();
  }
}
