class Scoreboard {
  private int score;
  private int highScore;

  // Write your methods here
}

public class Main {
  public static void main(String[] args) {
    Scoreboard board = new Scoreboard();
    board.addPoints(50);
    board.addPoints(-20);
    System.out.println(board.getScore() + " (best " + board.getHighScore() + ")");
  }
}
