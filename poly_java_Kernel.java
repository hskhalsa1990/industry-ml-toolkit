import java.util.Locale;

public class Kernel {
    public static void main(String[] args) {
        for (int i = 0; i < 21; i++)
            for (int j = 0; j < 21; j++) {
                double x = (i - 10) * 0.3, y = (j - 10) * 0.3;
                System.out.println(String.format(Locale.ROOT, "%.1f,%.1f,%.4f", x, y, Math.sin(Math.sqrt(x * x + y * y))));
            }
    }
}
