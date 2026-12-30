import java.util.*;

class TaxiTest {
  public static void main(String[] args) throws Exception {
    Taxi taxi = new Taxi("SH1", 3);
    Check.same("ride(10)", () -> taxi.ride(10), 30);
    taxi.drive(5);
    Check.same("ride(2)", () -> taxi.ride(2), 6);
    Check.same("takings", () -> taxi.takings(), 36);
    Vehicle vehicle = taxi;
    Check.same("a Vehicle variable can hold a Taxi", () -> vehicle.describe(), "SH1: 17 km");
    Check.done();
  }
}
