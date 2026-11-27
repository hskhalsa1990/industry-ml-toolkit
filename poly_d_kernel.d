import std.stdio, std.math;
void main() {
    foreach (i; 0 .. 21) foreach (j; 0 .. 21) {
        double x = (i - 10) * 0.3, y = (j - 10) * 0.3;
        writefln("%.1f,%.1f,%.4f", x, y, sin(sqrt(x * x + y * y)));
    }
}
