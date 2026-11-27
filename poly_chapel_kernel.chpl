use Math, IO;
for i in 0..20 do
  for j in 0..20 {
    const x = (i - 10) * 0.3, y = (j - 10) * 0.3;
    writef("%.1dr,%.1dr,%.4dr\n", x, y, sin(sqrt(x*x + y*y)));
  }
