class Memory {
  static class Box {
    int value;

    Box(int value) {
      this.value = value;
    }
  }

  static void swap(Box a, Box b) {
    Box temp = a;
    a = b;
    b = temp;
  }

  static void swapValues(Box a, Box b) {
    int temp = a.value;
    a.value = b.value;
    b.value = temp;
  }

  static Box grow(Box b) {
    b.value += 10;
    Box old = b;
    b = new Box(0);
    b.value = old.value + 1;
    return b;
  }

  public static void main(String[] args) {
    Box p = new Box(1);
    Box q = new Box(2);
    swap(p, q);
    System.out.println(p.value + " " + q.value);
    swapValues(p, q);
    System.out.println(p.value + " " + q.value);
    Box r = grow(p);
    System.out.println(p.value + " " + r.value);
    q = p;
    q.value = 50;
    System.out.println(p.value + " " + r.value);
  }
}
