abstract class Shape {
  public abstract double area();

  public String describe() {
    return String.format("area %.2f", this.area());
  }
}

class Square extends Shape {
  private double side;

  public Square(double side) {
    this.side = side;
  }

  @Override
  public double area() {
    return this.side * this.side;
  }
}

class Disc extends Shape {
  private double radius;

  public Disc(double radius) {
    this.radius = radius;
  }

  @Override
  public double area() {
    return Math.PI * this.radius * this.radius;
  }
}

class Shapes {
}
