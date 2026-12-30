import java.util.Arrays;

final class Menu {
  private final String[] dishes;

  public Menu(String[] dishes) {
    this.dishes = Arrays.copyOf(dishes, dishes.length);
  }

  public String[] dishes() {
    return Arrays.copyOf(this.dishes, this.dishes.length);
  }

  public Menu with(String dish) {
    String[] more = Arrays.copyOf(this.dishes, this.dishes.length + 1);
    more[this.dishes.length] = dish;
    return new Menu(more);
  }

  @Override
  public String toString() {
    return Arrays.toString(this.dishes);
  }
}
