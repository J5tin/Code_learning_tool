import java.util.ArrayList;

public class Guests {
  private ArrayList<String> names = new ArrayList<>();

  public boolean invite(String name) {
    names.add(name);
    return true;
  }

  public boolean cancel(String name) {
    return false;
  }

  public ArrayList<String> longNames(int n) {
    return names;
  }

  public int count() {
    return names.size();
  }
}
