class Finder {
  static int totalText(Object[] things) {
    int total = 0;
    for (Object thing : things) {
      if (thing instanceof String) {
        total += ((String) thing).length();
      }
    }
    return total;
  }
}
