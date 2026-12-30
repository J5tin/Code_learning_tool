import java.util.*;

class GuestsTest {
  public static void main(String[] args) throws Exception {
    Guests guests = new Guests();
    Check.same("invite Mei", () -> guests.invite("Mei"), true);
    Check.same("invite Mei again", () -> guests.invite("Mei"), false);
    Check.same("invite Priya", () -> guests.invite("Priya"), true);
    Check.same("invite Alexander", () -> guests.invite("Alexander"), true);
    Check.same("3 guests", () -> guests.count(), 3);
    Check.same("longNames(3)", () -> guests.longNames(3), List.of("Priya", "Alexander"));
    Check.same("cancel Mei", () -> guests.cancel("Mei"), true);
    Check.same("cancel Zoe, who is not there", () -> guests.cancel("Zoe"), false);
    Check.same("2 guests left", () -> guests.count(), 2);
    Check.done();
  }
}
