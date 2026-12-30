import java.util.Map;

class Contacts {
  private final Map<String, String> friends;
  private final Map<String, String> cities;

  public Contacts(Map<String, String> friends, Map<String, String> cities) {
    this.friends = friends;
    this.cities = cities;
  }

  private static Maybe<String> find(Map<String, String> map, String key) {
    return Maybe.of(map.get(key));
  }

  public String greeting(String name) {
    String friend = this.friends.get(name);
    if (friend == null) {
      return "No idea";
    }
    String city = this.cities.get(friend);
    if (city == null || city.length() < 3) {
      return "No idea";
    }
    return friend + " lives in " + city.toUpperCase();
  }
}
