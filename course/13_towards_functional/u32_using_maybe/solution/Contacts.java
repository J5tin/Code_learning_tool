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
    return find(this.friends, name)
        .flatMap(friend -> find(this.cities, friend)
            .filter(city -> city.length() >= 3)
            .map(city -> friend + " lives in " + city.toUpperCase()))
        .orElse("No idea");
  }
}
