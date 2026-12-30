public class Main {
  public static int multiply(int[] channelCodes) {
    int result = 1;
    for (int i = 0; i < channelCodes.length; i++) {
      result *= channelCodes[i];
    }
    return result;
  }

  public static int multiply(int num1, int num2, int num3) {
    return num1 * num2 * num3;
  }

  public static double multiply(double num1, double num2) {
    return num1 * num2;
  }

  public static void main(String[] args) {
    System.out.println("The result is " + multiply(new int[] {1, 2, 3, 4, 5}));
    System.out.println("The result is " + multiply(13, 8, 7));
    System.out.println("The result is " + multiply(1.5, 2.5));
  }
}
