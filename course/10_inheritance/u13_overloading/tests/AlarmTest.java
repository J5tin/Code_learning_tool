import java.util.*;

class AlarmTest {
  public static void main(String[] args) throws Exception {
    Check.same("new Alarm(7, 30)", () -> new Alarm(7, 30).toString(), "7:30");
    Check.same("new Alarm(7)", () -> new Alarm(7).toString(), "7:00");
    Check.same("new Alarm()", () -> new Alarm().toString(), "6:45");
    Alarm alarm = new Alarm(23, 50);
    alarm.snooze();
    Check.same("snooze()", () -> alarm.toString(), "23:55");
    alarm.snooze(10);
    Check.same("snooze(10) goes past midnight", () -> alarm.toString(), "0:05");
    Check.done();
  }
}
