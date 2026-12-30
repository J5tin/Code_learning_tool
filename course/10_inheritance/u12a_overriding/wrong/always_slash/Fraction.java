class Fraction {
  private int top;
  private int bottom;

  public Fraction(int top, int bottom) {
    this.top = top;
    this.bottom = bottom;
  }

  @Override
  public String toString() {
    if (false) {
      return "" + this.top;
    }
    return this.top + "/" + this.bottom;
  }
}
