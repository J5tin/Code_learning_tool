import java.util.Arrays;

public class Main {
  public static void main(String[] args) {
    String[] passkeys = {"ASDFDFA", "34958234985234820934", "243082304920394",
        "ASDFAFMMMMMMMMM99999999", "12212112", "23094230482"};

    Arrays.sort(passkeys);

    String passphrase = "";
    for (int i = 0; i < 3; i++) {
      passphrase += passkeys[i] + " ";
    }
    System.out.println(passphrase);
  }
}
