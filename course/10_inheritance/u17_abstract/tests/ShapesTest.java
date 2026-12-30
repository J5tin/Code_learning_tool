import java.util.*;

class ShapesTest {
  public static void main(String[] args) throws Exception {
    Shapes load = new Shapes(); // loads Shapes.java, where the other classes are
    Shape square = new Square(3);
    Shape disc = new Disc(3);
    Check.near("a square of side 3", () -> square.area(), 9);
    Check.near("a disc of radius 3", () -> disc.area(), 9 * Math.PI);
    Check.same("describe() uses the child's area()", () -> square.describe(), "area 9.00");
    Check.done();
  }
}
