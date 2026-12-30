import java.util.concurrent.CompletableFuture;

/** Slow calls to some faraway computer. */
interface Service {
  int flight(String city);

  int hotel(String city);

  CompletableFuture<String> pay(int amount);
}
