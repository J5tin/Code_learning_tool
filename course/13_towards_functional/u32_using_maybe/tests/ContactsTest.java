import java.util.*;

class ContactsTest {
  public static void main(String[] args) throws Exception {
    Contacts contacts = new Contacts(
        Map.of("Mei", "Ravi", "Ravi", "Zoe", "Ali", "Ben"),
        Map.of("Ravi", "Penang", "Ben", "KL"));
    Check.same("all known", () -> contacts.greeting("Mei"), "Ravi lives in PENANG");
    Check.same("the friend has no city", () -> contacts.greeting("Ravi"), "No idea");
    Check.same("no such person", () -> contacts.greeting("Nobody"), "No idea");
    Check.same("a short city", () -> contacts.greeting("Ali"), "No idea");
    Check.done();
  }
}
