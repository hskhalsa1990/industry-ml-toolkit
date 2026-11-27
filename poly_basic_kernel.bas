FOR i = 0 TO 20
  FOR j = 0 TO 20
    x = (i - 10) * .3: y = (j - 10) * .3
    z = SIN(SQR(x * x + y * y))
    PRINT USING "##.#"; x; : PRINT ","; : PRINT USING "##.#"; y; : PRINT ","; : PRINT USING "#.####"; z
  NEXT j
NEXT i
