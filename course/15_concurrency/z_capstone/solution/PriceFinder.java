import java.util.List;
import java.util.concurrent.CompletableFuture;

class PriceFinder {
  static List<Integer> prices(List<Shop> shops) {
    List<CompletableFuture<Integer>> futures = shops.stream()
        .map(shop -> CompletableFuture.supplyAsync(() -> shop.price()).exceptionally(e -> -1))
        .toList();
    return futures.stream()
        .map(future -> future.join())
        .toList();
  }

  static int cheapest(List<Shop> shops) {
    return prices(shops).stream()
        .filter(price -> price != -1)
        .reduce((a, b) -> Math.min(a, b))
        .orElse(-1);
  }
}
