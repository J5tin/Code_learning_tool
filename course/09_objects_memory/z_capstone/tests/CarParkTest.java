import java.util.*;

class CarParkTest {
  public static void main(String[] args) throws Exception {
    Check.privateFields(CarPark.class);
    CarPark park = new CarPark(2);
    CarPark other = new CarPark(1);
    Check.same("RATE", () -> CarPark.RATE, 2);
    Check.same("SBA1 enters", () -> park.enter("SBA1"), true);
    Check.same("SBA1 is already inside", () -> park.enter("SBA1"), false);
    Check.same("SBB2 enters", () -> park.enter("SBB2"), true);
    Check.same("full", () -> park.enter("SBC3"), false);
    Check.same("an unknown car", () -> park.leave("SBZ9", 3), -1);
    Check.same("SBA1 pays for 3 hours", () -> park.leave("SBA1", 3), 6);
    Check.same("SBA1 has left", () -> park.leave("SBA1", 3), -1);
    Check.same("now there is room", () -> park.enter("SBC3"), true);
    Check.same("earnings", () -> park.earnings(), 6);
    Check.same("SBC3 pays for 1 hour", () -> park.leave("SBC3", 1), 2);
    Check.same("earnings add up", () -> park.earnings(), 8);
    Check.same("another car park earned nothing", () -> other.earnings(), 0);
    Check.done();
  }
}
