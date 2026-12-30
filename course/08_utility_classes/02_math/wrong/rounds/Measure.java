public class Measure {
  public static double distance(double x1, double y1, double x2, double y2) {
    return Math.sqrt(Math.pow(x2 - x1, 2) + Math.pow(y2 - y1, 2));
  }

  public static int clamp(int value, int low, int high) {
    return Math.max(low, Math.min(high, value));
  }

  public static int boxesNeeded(int items, int size) {
    return (int) Math.round((double) items / size);
  }
}
