import java.util.*;
import java.util.concurrent.*;

class PriceFinderTest {
  public static void main(String[] args) throws Exception {
    CyclicBarrier together = new CyclicBarrier(2);
    Shop dear = () -> 90;
    Shop closed = () -> {
      throw new IllegalStateException("closed");
    };
    Shop cheap = () -> 40;
    Check.same("prices, in order", () -> PriceFinder.prices(List.of(dear, closed, cheap)), List.of(90, -1, 40));
    Check.same("cheapest", () -> PriceFinder.cheapest(List.of(dear, closed, cheap)), 40);
    Check.same("all closed", () -> PriceFinder.cheapest(List.of(closed)), -1);
    Check.same("no shops", () -> PriceFinder.cheapest(List.of()), -1);
    Shop waits = () -> {
      try {
        together.await(2, TimeUnit.SECONDS);
        return 7;
      } catch (InterruptedException | BrokenBarrierException | TimeoutException e) {
        return -7;
      }
    };
    Check.same("shops are asked at the same time", () -> PriceFinder.prices(List.of(waits, waits)), List.of(7, 7));
    Check.done();
  }
}
