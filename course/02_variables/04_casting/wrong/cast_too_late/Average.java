public class Average {
  public static void main(String[] args) {
    int total = 17;
    int ratings = 4;
    double average = (double) (total / ratings);
    int stars = (int) average;
    System.out.println("Average: " + average);
    System.out.println("Full stars: " + stars);
  }
}
