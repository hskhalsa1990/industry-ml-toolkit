# sed has no arithmetic, so it cannot compute sin(). Its natural role in this project is
# post-processing: turn the "x,y,z" CSV from any kernel into gnuplot `splot` blocks
# (space separated, one blank line between grid rows).   Usage: sed -E -f kernel.sed out.csv
s/^([-0-9.]+),([-0-9.]+),([-0-9.]+)$/\1 \2 \3/
1!{
  /^[-0-9.]+ -3\.0+ /i\

}
