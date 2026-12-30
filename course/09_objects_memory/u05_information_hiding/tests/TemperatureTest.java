import java.util.*;

class TemperatureTest {
  public static void main(String[] args) throws Exception {
    Temperature boiling = new Temperature(100);
    Check.near("celsius()", () -> boiling.celsius(), 100);
    Check.near("fahrenheit()", () -> boiling.fahrenheit(), 212);
    Check.near("nothing is colder than absolute zero", () -> new Temperature(-500).celsius(), -273.15);
    Check.done();
  }
}
