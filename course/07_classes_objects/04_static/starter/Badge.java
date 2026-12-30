public class Badge {
  static int count = 0;
  int number;
  String owner;

  Badge(String owner) {
    count++;
    this.number = count;
    this.owner = owner;
  }

  public static void main(String[] args) {
    Badge a = new Badge("Mei");
    Badge b = new Badge("Mei");
    Badge c = a;
    c.owner = "Ravi";
    System.out.println(a.number + " " + b.number + " " + c.number);
    System.out.println(Badge.count);
    System.out.println(a.owner + " " + b.owner);
    System.out.println(a == b);
    System.out.println(a == c);
  }
}
