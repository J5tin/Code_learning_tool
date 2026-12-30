/** Turns a T into an R. */
@FunctionalInterface
interface Transformer<T, R> {
  R transform(T t);
}
