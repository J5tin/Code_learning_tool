class Shape {
  public double area() {
    return 0;
  }

  public String describe() {
    return String.format("area %.2f", this.area());
  }
}

class Square extends Shape {
  public Square(double side) {
  }

  @Override
  public double area() {
    return 0;
  }
}

class Disc extends Shape {
  public Disc(double radius) {
  }

  @Override
  public double area() {
    return 0;
  }
}

class Shapes {
}
