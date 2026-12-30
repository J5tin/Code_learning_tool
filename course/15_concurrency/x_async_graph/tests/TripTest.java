import java.util.*;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ConcurrentLinkedQueue;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicInteger;

/** Records every job, and holds the first two until plan has returned. */
class Work {
  static volatile boolean watching = false;
  static final CountDownLatch returned = new CountDownLatch(1);
  static final CountDownLatch lookups = new CountDownLatch(2);
  static final CountDownLatch bookings = new CountDownLatch(2);
  static final AtomicInteger alone = new AtomicInteger();
  static final AtomicInteger early = new AtomicInteger();
  static final ConcurrentLinkedQueue<String> jobs = new ConcurrentLinkedQueue<>();

  static void await(CountDownLatch latch, AtomicInteger problem) {
    try {
      if (!latch.await(1, TimeUnit.SECONDS)) {
        problem.incrementAndGet();
      }
    } catch (InterruptedException e) {
      problem.incrementAndGet();
    }
  }

  static int job(CountDownLatch partners, String name, int answer, int watchedAnswer) {
    if (!watching) {
      return answer;
    }
    jobs.add(name);
    if (partners == lookups) {
      await(returned, early);
    }
    if (partners != null) {
      partners.countDown();
      await(partners, alone);
    }
    return watchedAnswer;
  }

  static int dates(int month) {
    return job(lookups, "dates " + month, month * 2, 31);
  }

  static int budget(int month) {
    return job(lookups, "budget " + month, 100 + month, 17);
  }

  static int flight(int dates, int budget) {
    return job(bookings, "flight " + dates + " " + budget, dates + budget, 5);
  }

  static int hotel(int dates, int budget) {
    return job(bookings, "hotel " + dates + " " + budget, dates * 3 + budget, 8);
  }

  static int total(int flight, int hotel) {
    return job(null, "total " + flight + " " + hotel, flight + hotel, 99);
  }
}

class TripTest {
  public static void main(String[] args) throws Exception {
    Check.same("the slow answer", () -> Trip.planSlowly(5), 250);
    Check.same("the same answer", () -> Trip.plan(5).get(4, TimeUnit.SECONDS), 250);
    Work.watching = true;  // from here on, the jobs give odd answers, to see where they go
    CompletableFuture<Integer> trip = Trip.plan(7);
    Work.returned.countDown();
    Check.same("the answer comes from total", () -> trip.get(4, TimeUnit.SECONDS), 99);
    Check.same("each job ran once, with the right numbers", () -> Work.jobs.stream().sorted().toList(),
        List.of("budget 7", "dates 7", "flight 31 17", "hotel 31 17", "total 5 8"));
    Check.same("jobs still waiting for plan to return", () -> Work.early.get(), 0);
    Check.same("jobs that had to wait alone", () -> Work.alone.get(), 0);
    Check.done();
  }
}
