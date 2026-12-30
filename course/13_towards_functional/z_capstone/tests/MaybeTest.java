import java.util.*;

class MaybeTest {
  public static void main(String[] args) throws Exception {
    Maybe<String> tea = Maybe.of("teh");
    Maybe<String> nothing = Maybe.of(null);
    Check.same("some prints", () -> tea.toString(), "[teh]");
    Check.same("none prints", () -> nothing.toString(), "[]");
    Check.same("some(null) is not none", () -> Maybe.some(null).toString(), "[null]");
    Check.same("none is shared", () -> (Object) Maybe.<Integer>none() == (Object) nothing, true);
    Maybe<Integer> size = tea.map(s -> s.length());
    Check.same("map", () -> size.toString(), "[3]");
    Check.same("map to null is still some", () -> tea.map(s -> null).toString(), "[null]");
    Check.same("map on none", () -> nothing.map(s -> s.length()).toString(), "[]");
    Check.same("filter passes", () -> tea.filter(s -> s.startsWith("t")).toString(), "[teh]");
    Check.same("filter fails", () -> tea.filter(s -> s.isEmpty()).toString(), "[]");
    Maybe<Number> number = tea.flatMap(s -> Maybe.some(s.length()));
    Check.same("flatMap does not nest", () -> number.toString(), "[3]");
    Check.same("flatMap to none", () -> tea.flatMap(s -> Maybe.none()).toString(), "[]");
    Check.same("orElse", () -> tea.orElse("x") + nothing.orElse("x"), "tehx");
    Check.same("orElseGet on none", () -> nothing.orElseGet(() -> "made"), "made");
    Check.same("orElseGet does not run the producer", () -> tea.orElseGet(() -> {
      throw new IllegalStateException("the producer ran");
    }), "teh");
    Transformer<Object, String> describe = o -> "<" + o + ">";
    Check.same("map takes a function on Object", () -> tea.map(describe).toString(), "[<teh>]");
    BooleanCondition<Object> always = o -> true;
    Check.same("filter takes a condition on Object", () -> tea.filter(always).toString(), "[teh]");
    Check.done();
  }
}
