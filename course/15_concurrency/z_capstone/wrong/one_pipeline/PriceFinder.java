import java.util.List;
import java.util.concurrent.CompletableFuture;

class PriceFinder {
  static List<Integer> prices(List<Shop> shops) {
    return shops.stream()
        .map(shop -> CompletableFuture.supplyAsync(() -> shop.price()).exceptionally(e -> -1))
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
