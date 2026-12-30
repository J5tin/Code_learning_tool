// Write your three classes here

public class Main {
  public static void main(String[] args) {
    Post text = new Post("alex", "Best coffee", 42);
    MediaPost photo = new MediaPost("jordan", "Sunset", 128, "Photo");
    Story story = new Story("robin", "Backstage", 89, "Video", 15);

    text.display();
    photo.display();
    story.display();
    story.watch();
    story.watch();
    story.display();
    System.out.println("Total views: " + story.getViewCount());
  }
}
