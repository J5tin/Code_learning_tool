/** Answers yes or no about a T. */
@FunctionalInterface
interface BooleanCondition<T> {
  boolean test(T t);
}
