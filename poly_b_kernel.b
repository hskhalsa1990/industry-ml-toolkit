/* Original B has no floating point: values are integers.
   Output columns are x*10, y*10 and z*10000 (scaled). Taylor series for sin. */
isqrt(n) { auto r, k; r = n; if (n <= 0) return(0);
  k = 0; while (k < 40) { r = (r + n / r) / 2; k++; } return(r); }
sinfx(x) { /* x scaled by 10000 */
  auto t, s, k;
  t = x; s = x; k = 1;
  while (k < 9) { t = -t * (x / 100) / 100 / ((2*k) * (2*k+1)); s = s + t; k++; }
  return(s); }
main() {
  auto i, j, x, y, r;
  i = 0;
  while (i < 21) { j = 0;
    while (j < 21) {
      x = (i - 10) * 3; y = (j - 10) * 3;            /* tenths */
      r = isqrt((x*x + y*y) * 10000) * 100 / 10;      /* sqrt, scaled 1e4 */
      printf("%d,%d,%d*n", (i - 10) * 3, (j - 10) * 3, sinfx(r * 10 / 10));
      j++; }
    i++; }
}
