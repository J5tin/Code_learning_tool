public class Playlist {
  public static void main(String[] args) {
    String[] songs = {"Sunrise", "Rainy Day", "Traffic", "Midnight"};
    System.out.println("First: " + songs[0]);
    System.out.println("Last: " + songs[songs.length - 1]);
    System.out.println("Songs: " + songs.length);
    songs[1] = "Sunny Day";
    System.out.println("Second: " + songs[1]);
  }
}
