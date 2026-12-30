import java.util.ArrayList;

public class Guests {
  private ArrayList<String> names = new ArrayList<>();

  public boolean invite(String name) {
    if (names.contains(name)) {
      return false;
    }
    names.add(name);
    return true;
  }

  public boolean cancel(String name) {
    return names.remove(name);
  }

  public ArrayList<String> longNames(int n) {
    ArrayList<String> result = new ArrayList<>();
    for (String name : names) {
      if (name.length() >= n) {
        result.add(name);
      }
    }
    return result;
  }

  public int count() {
    return names.size();
  }
}
