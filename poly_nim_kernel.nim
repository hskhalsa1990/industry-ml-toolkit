import math, strutils
for i in 0 .. 20:
  for j in 0 .. 20:
    let x = float(i - 10) * 0.3
    let y = float(j - 10) * 0.3
    echo formatFloat(x, ffDecimal, 1), ",", formatFloat(y, ffDecimal, 1), ",", formatFloat(sin(sqrt(x * x + y * y)), ffDecimal, 4)
