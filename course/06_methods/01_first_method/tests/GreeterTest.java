import java.util.*;

class GreeterTest {
  public static void main(String[] args) throws Exception {
    Check.prints("wave()", () -> Greeter.wave(), "Hello there!");
    Check.prints("greetTwice()", () -> Greeter.greetTwice(), "Hello there!\nHello there!");
    Check.done();
  }
}
