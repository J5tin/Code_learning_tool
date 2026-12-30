import java.util.List;
import java.util.function.BiFunction;
import java.util.function.BinaryOperator;
import java.util.function.UnaryOperator;

/** The parts of a reduce, and a run method that cuts the data at the given places. */
record Reduction<T, U>(
    U identity,
    BiFunction<U, T, U> accumulator,
    BinaryOperator<U> combiner,
    UnaryOperator<U> finish) {

  U run(List<T> data, int... cuts) {
    int from = 0;
    U result = null;
    for (int i = 0; i <= cuts.length; i++) {
      int to = i < cuts.length ? cuts[i] : data.size();
      U piece = this.piece(data.subList(from, to));
      result = i == 0 ? piece : this.combiner.apply(result, piece);
      from = to;
    }
    return this.finish.apply(result);
  }

  private U piece(List<T> data) {
    U result = this.identity;
    for (T item : data) {
      result = this.accumulator.apply(result, item);
    }
    return result;
  }
}
