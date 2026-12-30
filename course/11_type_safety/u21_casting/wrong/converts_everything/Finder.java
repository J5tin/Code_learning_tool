class Finder {
  static int totalText(Object[] things) {
    int total = 0;
    for (Object thing : things) {
      if (thing != null) {
        total += thing.toString().length();
      }
    }
    return total;
  }
}
