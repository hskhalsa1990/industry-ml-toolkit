import kotlin.math.*

fun main() {
    for (i in 0..20) for (j in 0..20) {
        val x = (i - 10) * 0.3
        val y = (j - 10) * 0.3
        println("%.1f,%.1f,%.4f".format(java.util.Locale.ROOT, x, y, sin(sqrt(x * x + y * y))))
    }
}
