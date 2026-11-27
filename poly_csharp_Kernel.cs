using System;
class Kernel {
    static void Main() {
        for (int i = 0; i < 21; i++)
            for (int j = 0; j < 21; j++) {
                double x = (i - 10) * 0.3, y = (j - 10) * 0.3;
                Console.WriteLine(string.Format(System.Globalization.CultureInfo.InvariantCulture,
                    "{0:F1},{1:F1},{2:F4}", x, y, Math.Sin(Math.Sqrt(x * x + y * y))));
            }
    }
}
