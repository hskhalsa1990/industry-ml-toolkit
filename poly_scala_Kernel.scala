@main def kernel(): Unit =
  for i <- 0 to 20; j <- 0 to 20 do
    val x = (i - 10) * 0.3
    val y = (j - 10) * 0.3
    println("%.1f,%.1f,%.4f".formatLocal(java.util.Locale.ROOT, x, y, math.sin(math.sqrt(x * x + y * y))))
