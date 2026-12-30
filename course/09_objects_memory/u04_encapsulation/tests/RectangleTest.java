import java.util.*;

class RectangleTest {
  public static void main(String[] args) throws Exception {
    Rectangle door = new Rectangle(3, 5);
    Rectangle box = new Rectangle(2, 5);
    Rectangle plank = new Rectangle(1, 6);
    Check.near("area", () -> door.area(), 15);
    Check.near("perimeter", () -> door.perimeter(), 16);
    Check.near("a second rectangle has its own size", () -> box.area(), 10);
    Check.same("the box fits", () -> door.canHold(box), true);
    Check.same("the plank is too long", () -> door.canHold(plank), false);
    Check.same("a rectangle holds itself", () -> door.canHold(door), true);
    Check.done();
  }
}
