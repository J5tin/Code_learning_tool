class Scoreboard {
  private int score;
  private int highScore;

  public int getScore() {
    return score;
  }

  public int getHighScore() {
    return highScore;
  }

  public void addPoints(int points) {
    score += points;
    if (score > highScore) {
      highScore = score;
    }
  }
}

public class Main {
  public static void main(String[] args) {
    Scoreboard board = new Scoreboard();
    board.addPoints(50);
    board.addPoints(-20);
    System.out.println(board.getScore() + " (best " + board.getHighScore() + ")");
  }
}
