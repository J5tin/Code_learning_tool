import java.util.*;

class PhoneTest {
  public static void main(String[] args) throws Exception {
    Phone phone = new Phone(25);
    Check.same("25 is not low", () -> phone.isLow(), false);
    Check.same("first video", () -> phone.playVideo(), true);
    Check.same("15 is low", () -> phone.isLow(), true);
    phone.charge(5);
    Check.same("20 is not low", () -> phone.isLow(), false);
    Check.same("exactly enough, twice", () -> phone.playVideo() && phone.playVideo(), true);
    Check.same("empty: no video", () -> phone.playVideo(), false);
    phone.charge(500);
    int videos = 0;
    while (videos < 50 && phone.playVideo()) {
      videos++;
    }
    int played = videos;
    Check.same("a full battery plays 10 videos", () -> played, 10);
    Check.done();
  }
}
