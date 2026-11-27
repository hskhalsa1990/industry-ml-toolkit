$ci = [Globalization.CultureInfo]::InvariantCulture
foreach ($i in 0..20) {
  foreach ($j in 0..20) {
    $x = ($i - 10) * 0.3; $y = ($j - 10) * 0.3
    $z = [Math]::Sin([Math]::Sqrt($x * $x + $y * $y))
    "{0},{1},{2}" -f $x.ToString("F1", $ci), $y.ToString("F1", $ci), $z.ToString("F4", $ci)
  }
}
