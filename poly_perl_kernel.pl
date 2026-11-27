use strict; use warnings;
for my $i (0 .. 20) {
    for my $j (0 .. 20) {
        my ($x, $y) = (($i - 10) * 0.3, ($j - 10) * 0.3);
        printf "%.1f,%.1f,%.4f\n", $x, $y, sin(sqrt($x * $x + $y * $y));
    }
}
