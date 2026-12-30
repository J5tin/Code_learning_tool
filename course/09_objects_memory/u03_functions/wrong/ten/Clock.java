class Clock {
  static String format(int seconds) {
    int h = seconds / 3600;
    int m = seconds % 3600 / 60;
    int s = seconds % 60;
    return twoDigits(h) + ":" + twoDigits(m) + ":" + twoDigits(s);
  }

  static String twoDigits(int n) {
    if (n <= 10) {
      return "0" + n;
    }
    return "" + n;
  }
}
