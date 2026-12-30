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
    return CompletableFuture.completedFuture(planSlowly(month));
  }
}
