/** Produces a T when asked. */
@FunctionalInterface
interface Producer<T> {
  T produce();
}
