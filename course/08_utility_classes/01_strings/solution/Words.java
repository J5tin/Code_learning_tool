public class Words {
  public static boolean isYes(String answer) {
    return answer.toLowerCase().equals("yes");
  }

  public static String initials(String name) {
    String result = "";
    for (String word : name.split(" ")) {
      result += word.charAt(0);
    }
    return result.toUpperCase();
  }

  public static String reverse(String text) {
    String result = "";
    for (int i = text.length() - 1; i >= 0; i--) {
      result += text.charAt(i);
    }
    return result;
  }
}
