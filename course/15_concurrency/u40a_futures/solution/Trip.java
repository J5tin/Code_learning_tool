import java.util.concurrent.CompletableFuture;

class Trip {
  private final Service service;

  public Trip(Service service) {
    this.service = service;
  }

  public CompletableFuture<Integer> cost(String city) {
    CompletableFuture<Integer> flight =
        CompletableFuture.supplyAsync(() -> this.service.flight(city));
    CompletableFuture<Integer> hotel =
        CompletableFuture.supplyAsync(() -> this.service.hotel(city));
    return flight.thenCombine(hotel, (a, b) -> a + b);
  }

  public CompletableFuture<String> book(String city) {
    return this.cost(city).thenCompose(amount -> this.service.pay(amount));
  }
}
