import java.util.*;

class SearchTest {
  public static void main(String[] args) throws Exception {
    int[] data = {4, 8, 15, 8};
    Check.same("indexOf(data, 4)", () -> Search.indexOf(data, 4), 0);
    Check.same("indexOf(data, 8) is the first one", () -> Search.indexOf(data, 8), 1);
    Check.same("indexOf(data, 15)", () -> Search.indexOf(data, 15), 2);
    Check.same("indexOf finds the last one", () -> Search.indexOf(new int[] {1, 2, 3}, 3), 2);
    Check.same("indexOf(data, 99)", () -> Search.indexOf(data, 99), -1);
    Check.same("doubled(data)", () -> Search.doubled(data), new int[] {8, 16, 30, 16});
    Check.same("data is unchanged", () -> data, new int[] {4, 8, 15, 8});
    Check.done();
  }
}
