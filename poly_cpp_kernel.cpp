#include <cmath>
#include <cstdio>
int main() {
    for (int i = 0; i < 21; ++i)
        for (int j = 0; j < 21; ++j) {
            const double x = (i - 10) * 0.3, y = (j - 10) * 0.3;
            std::printf("%.1f,%.1f,%.4f\n", x, y, std::sin(std::hypot(x, y)));
        }
}
