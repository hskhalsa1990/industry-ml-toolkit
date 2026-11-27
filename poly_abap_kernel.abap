REPORT zkernel.
DATA: x TYPE f, y TYPE f, z TYPE f, r TYPE f.
DO 21 TIMES.
  DATA(i) = sy-index - 11.
  DO 21 TIMES.
    DATA(j) = sy-index - 11.
    x = i * '0.3'. y = j * '0.3'.
    r = sqrt( x * x + y * y ). z = sin( r ).
    WRITE: / |{ x DECIMALS = 1 },{ y DECIMALS = 1 },{ z DECIMALS = 4 }|.
  ENDDO.
ENDDO.
