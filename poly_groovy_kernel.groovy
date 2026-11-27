(0..20).each { i ->
  (0..20).each { j ->
    double x = (i - 10) * 0.3, y = (j - 10) * 0.3
    println String.format(Locale.ROOT, "%.1f,%.1f,%.4f", x, y, Math.sin(Math.sqrt(x * x + y * y)))
  }
}
