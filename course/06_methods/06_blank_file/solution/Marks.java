public class Marks {
  public static double average(int[] marks) {
    if (marks.length == 0) {
      return 0.0;
    }
    int total = 0;
    for (int mark : marks) {
      total += mark;
    }
    return (double) total / marks.length;
  }

  public static boolean passed(int mark) {
    return mark >= 50;
  }

  public static int countPasses(int[] marks) {
    int count = 0;
    for (int mark : marks) {
      if (passed(mark)) {
        count++;
      }
    }
    return count;
  }

  public static String report(int[] marks) {
    return countPasses(marks) + " of " + marks.length + " passed, average " + average(marks);
  }
}
