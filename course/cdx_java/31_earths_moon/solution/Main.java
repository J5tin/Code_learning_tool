public class Main {
  public static double earthMoonWeight(String name, int weight, String unit) {
    return weight * (1.62 / 9.81);
  }

  public static void main(String[] args) {
    String name = "Max";
    int weight = 30;
    String unit = "lbs";

    double moonWeight = earthMoonWeight(name, weight, unit);
    System.out.println("Hi " + name + "! Your weight on Earth is " + weight + unit
        + " and on the moon it is about " + moonWeight + unit + ".");
  }
}
