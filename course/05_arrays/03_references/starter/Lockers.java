public class Lockers {
  public static void main(String[] args) {
    int[] a = {1, 2, 3};
    int[] b = a;
    int[] c = new int[3];
    b[1] = 20;
    System.out.println(a[1]);
    System.out.println(c[1]);
    c = a;
    c[0] = 10;
    System.out.println(b[0]);
    int x = a[2];
    int y = x;
    y = 99;
    System.out.println(x + " " + a[2]);
  }
}
