import java.util.*;

class StackTest {
  public static void main(String[] args) throws Exception {
    Stack<Integer> ints = new Stack<>(3);
    Check.same("push", () -> ints.push(4) && ints.push(9) && ints.push(2), true);
    Check.same("full", () -> ints.push(5), false);
    Check.same("pop gives the newest", () -> ints.pop(), 2);
    Check.same("size", () -> ints.size(), 2);
    Check.fails("pop when empty", NoSuchElementException.class, () -> new Stack<String>(1).pop());
    Stack<Number> numbers = new Stack<>(2);
    numbers.push(0.5);
    numbers.pushAll(ints);
    Check.same("pushAll stops when full", () -> numbers.size(), 2);
    Check.same("and leaves the rest", () -> ints.size(), 1);
    Check.same("the moved item", () -> numbers.pop(), 9);
    Stack<String> words = new Stack<>(5);
    words.push("kopi");
    words.push("teh");
    words.push("milo");
    String best = Stack.largest(words);
    Check.same("largest", () -> best, "teh");
    Check.same("largest empties the stack", () -> words.size(), 0);
    words.push("one");
    Check.same("largest of one", () -> Stack.largest(words), "one");
    Check.same("largest of nothing", () -> Stack.largest(new Stack<Integer>(1)), null);
    Check.done();
  }
}
