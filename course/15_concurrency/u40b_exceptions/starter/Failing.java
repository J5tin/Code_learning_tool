import java.util.concurrent.CompletableFuture;
import java.util.concurrent.CompletionException;

class Failing {
  static int half(int x) {
    if (x % 2 == 1) {
      throw new IllegalArgumentException("odd " + x);
    }
    return x / 2;
  }

  static CompletableFuture<Integer> start(int x) {
    return CompletableFuture.supplyAsync(() -> half(x)).thenApply(y -> y + 1);
  }

  public static void main(String[] args) {
    System.out.println(start(8).handle((v, e) -> e == null ? v : -1).join());
    System.out.println(start(3).handle((v, e) -> e == null ? v : -1).join());
    System.out.println(start(3).exceptionally(e -> 0).thenApply(y -> y + 100).join());
    System.out.println(start(8).exceptionally(e -> 0).thenApply(y -> y + 100).join());
    try {
      System.out.println(start(5).join());
    } catch (CompletionException e) {
      System.out.println(e.getCause().getMessage());
    }
  }
}
