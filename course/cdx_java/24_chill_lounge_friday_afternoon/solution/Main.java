import java.util.Arrays;

public class Main {
  public static void main(String[] args) {
    int[] playlistA = {3094234, 12323, 90990, 373737, 128732, 787};
    int[] playlistB = {128732, 787, 3094234, 90990, 12323, 373737};

    Arrays.sort(playlistA);
    Arrays.sort(playlistB);

    if (Arrays.equals(playlistA, playlistB)) {
      System.out.println("This is the same playlist!");
    } else {
      System.out.println("No match was found.");
    }
  }
}
