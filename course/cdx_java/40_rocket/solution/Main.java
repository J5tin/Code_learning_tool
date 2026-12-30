public class Main {
  public static int launchCalculator(double speed, double time) {
    double distance = speed * time;
    int rounded = (int) Math.round(distance);
    System.out.println("Rounded distance: " + rounded + " meters");
    return rounded;
  }

  public static void main(String[] args) {
    launchCalculator(2500.5, 7.5);
  }
}
