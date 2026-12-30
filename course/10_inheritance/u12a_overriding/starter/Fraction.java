class Fraction {
  private int top;
  private int bottom;

  public Fraction(int top, int bottom) {
    this.top = top;
    this.bottom = bottom;
  }

  public String tostring() {
    return this.top + "/" + this.bottom;
  }
}
