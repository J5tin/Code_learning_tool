public class Logic {
  public static void main(String[] args) {
    int age = 15;
    boolean member = true;
    int count = 0;
    System.out.println(age > 12 && age < 18);
    System.out.println(age < 12 || !member);
    System.out.println(member || age > 20 && age < 10);
    System.out.println(!(age == 15));
    System.out.println(count != 0 && 10 / count > 1);
  }
}
