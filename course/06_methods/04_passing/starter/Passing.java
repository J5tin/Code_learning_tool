public class Passing {
  static void addOne(int n) {
    n = n + 1;
  }

  static void fill(int[] values) {
    values[0] = 7;
  }

  static void replace(int[] values) {
    values = new int[] {100, 100};
  }

  static int doubled(int n) {
    return n * 2;
  }

  public static void main(String[] args) {
    int n = 5;
    addOne(n);
    System.out.println(n);
    int[] data = {1, 2};
    fill(data);
    System.out.println(data[0]);
    replace(data);
    System.out.println(data[0]);
    doubled(n);
    System.out.println(n);
    n = doubled(n);
    System.out.println(n);
  }
}
