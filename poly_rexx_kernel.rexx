/* REXX has no sin(); RXMATH/Regina's rxmath library adds it. */
call RxFuncAdd 'MathLoadFuncs', 'rexxmath', 'MathLoadFuncs'
call MathLoadFuncs
do i = 0 to 20
  do j = 0 to 20
    x = (i - 10) * 0.3; y = (j - 10) * 0.3
    say format(x,,1)','format(y,,1)','format(MathSin(MathSqrt(x*x + y*y), 6, 'R'),,4)
  end
end
