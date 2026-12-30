import java.util.concurrent.CompletableFuture;

class Trip {
  public static int planSlowly(int month) {
    int dates = Work.dates(month);
    int budget = Work.budget(month);
    int flight = Work.flight(dates, budget);
    int hotel = Work.hotel(dates, budget);
    return Work.total(flight, hotel);
  }

  public static CompletableFuture<Integer> plan(int month) {
    return CompletableFuture.supplyAsync(() -> planSlowly(month));
  }

  static CompletableFuture<Integer> old(int month) {
    CompletableFuture<Integer> dates = CompletableFuture.supplyAsync(() -> Work.dates(month));
    CompletableFuture<Integer> budget = CompletableFuture.supplyAsync(() -> Work.budget(month));
    CompletableFuture<Integer> flight =
        dates.thenCombineAsync(budget, (d, b) -> Work.flight(d, b));
    CompletableFuture<Integer> hotel =
        dates.thenCombineAsync(budget, (d, b) -> Work.hotel(d, b));
    return flight.thenCombine(hotel, (f, h) -> Work.total(f, h));
  }
}
