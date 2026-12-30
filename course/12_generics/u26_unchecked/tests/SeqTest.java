import java.util.*;

class SeqTest {
  public static void main(String[] args) throws Exception {
    Seq<String> seq = new Seq<>(2);
    seq.set(0, "a");
    seq.set(1, "b");
    Check.same("get", () -> seq.get(0) + seq.get(1), "ab");
    Seq<Integer> none = Seq.empty();
    Check.same("empty", () -> none.size(), 0);
    Check.done();
  }
}
