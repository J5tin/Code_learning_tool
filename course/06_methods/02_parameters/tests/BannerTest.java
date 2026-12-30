import java.util.*;

class BannerTest {
  public static void main(String[] args) throws Exception {
    Check.prints("line(\"=\", 5)", () -> Banner.line("=", 5), "=====");
    Check.prints("line(\"-\", 3)", () -> Banner.line("-", 3), "---");
    Check.prints("box(\"Menu\")", () -> Banner.box("Menu"), "====\nMenu\n====");
    Check.done();
  }
}
