class Clock {
  static String format(int seconds) {
    int h = seconds / 3600;
    int m = seconds % 3600 / 60;
    int s = seconds % 60;
    String result = "";
    if (h < 10) {
      result += "0";
    }
    result += h + ":";
    if (m < 9) {
      result += "0";
    }
    result += m + ":";
    if (s < 10) {
      result += "0";
    }
    return result + s;
  }

  static String twoDigits(int n) {
    return "";
  }
}
