public class Kernel {
  public static void run() {
    for (Integer i = 0; i < 21; i++) {
      for (Integer j = 0; j < 21; j++) {
        Decimal x = (i - 10) * 0.3, y = (j - 10) * 0.3;
        Double r = Math.sqrt((x * x + y * y).doubleValue());
        System.debug(x.setScale(1) + ',' + y.setScale(1) + ',' + Decimal.valueOf(Math.sin(r)).setScale(4));
      }
    }
  }
}
