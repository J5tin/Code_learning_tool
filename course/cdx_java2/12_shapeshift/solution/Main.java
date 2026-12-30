class Shape {
  double area() {
    return 0;
  }
}

class Square extends Shape {
  private double side;

  Square(double side) {
    this.side = side;
  }

  @Override
  double area() {
    return side * side;
  }
}

class Circle extends Shape {
  private double radius;

  Circle(double radius) {
    this.radius = radius;
  }

  @Override
  double area() {
    return Math.PI * radius * radius;
  }
}

public class Main {
  public static void main(String[] args) {
    Shape first = new Square(3);
    Shape second = new Circle(1);
    System.out.println(first.area());
    System.out.println(second.area());
  }
}
