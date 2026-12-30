import java.util.*;
import java.util.concurrent.*;

class TripTest {
  public static void main(String[] args) throws Exception {
    CyclicBarrier together = new CyclicBarrier(2);
    class Slow implements Service {
      private int answer(int value) {
        try {
          together.await(2, TimeUnit.SECONDS);
          return value;
        } catch (InterruptedException | BrokenBarrierException | TimeoutException e) {
          return -1000;
        }
      }

      public int flight(String city) {
        return this.answer(300);
      }

      public int hotel(String city) {
        return this.answer(150);
      }

      public CompletableFuture<String> pay(int amount) {
        return CompletableFuture.supplyAsync(() -> "paid " + amount);
      }
    }
    Trip trip = new Trip(new Slow());
    Check.same("flight and hotel run at the same time", () -> trip.cost("Tokyo").get(8, TimeUnit.SECONDS), 450);
    Check.same("book", () -> trip.book("Tokyo").get(8, TimeUnit.SECONDS), "paid 450");
    Check.done();
  }
}
