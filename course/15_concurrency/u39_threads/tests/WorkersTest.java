import java.util.*;
import java.util.concurrent.*;

class WorkersTest {
  public static void main(String[] args) throws Exception {
    CyclicBarrier together = new CyclicBarrier(3);
    Set<Long> ids = ConcurrentHashMap.newKeySet();
    Queue<String> finished = new ConcurrentLinkedQueue<>();
    Runnable job = () -> {
      try {
        ids.add(Thread.currentThread().threadId());
        together.await(2, TimeUnit.SECONDS);
        Thread.sleep(100);
        finished.add("done");
      } catch (InterruptedException | BrokenBarrierException | TimeoutException e) {
        finished.add("gave up");
      }
    };
    long main = Thread.currentThread().threadId();
    Workers.runAll(new Runnable[] {job, job, job});
    List<String> atReturn = new ArrayList<>(finished);
    Check.same("all three ran together and had finished", () -> atReturn, List.of("done", "done", "done"));
    Check.same("in three different threads", () -> ids.size(), 3);
    Check.same("none of them was main", () -> ids.contains(main), false);
    Check.done();
  }
}
