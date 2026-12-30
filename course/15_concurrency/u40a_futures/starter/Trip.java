import java.util.concurrent.CompletableFuture;

class Trip {
  private final Service service;

  public Trip(Service service) {
    this.service = service;
  }

  public CompletableFuture<Integer> cost(String city) {
    int flight = this.service.flight(city);
    int hotel = this.service.hotel(city);
    return CompletableFuture.completedFuture(flight + hotel);
  }

  public CompletableFuture<String> book(String city) {
    return CompletableFuture.completedFuture("");
  }
}
