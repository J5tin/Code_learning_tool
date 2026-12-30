import java.util.*;

class ClockTest {
  public static void main(String[] args) throws Exception {
    Check.same("twoDigits(5)", () -> Clock.twoDigits(5), "05");
    Check.same("twoDigits(10)", () -> Clock.twoDigits(10), "10");
    Check.same("format(3725)", () -> Clock.format(3725), "01:02:05");
    Check.same("format(550), nine minutes", () -> Clock.format(550), "00:09:10");
    Check.same("format(0)", () -> Clock.format(0), "00:00:00");
    Check.done();
  }
}
