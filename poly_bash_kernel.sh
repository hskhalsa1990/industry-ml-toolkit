#!/usr/bin/env bash
# Loops and formatting in Bash; bc -l supplies s() (sine) and sqrt().
for ((i = 0; i <= 20; i++)); do
  for ((j = 0; j <= 20; j++)); do
    x=$(echo "scale=10; ($i - 10) * 3 / 10" | bc -l)
    y=$(echo "scale=10; ($j - 10) * 3 / 10" | bc -l)
    z=$(echo "scale=12; s(sqrt($x * $x + $y * $y))" | bc -l)
    printf '%.1f,%.1f,%.4f\n' "$x" "$y" "$z"
  done
done
