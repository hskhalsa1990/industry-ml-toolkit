for(i, 0, 20,
  for(j, 0, 20,
    x := (i - 10) * 0.3
    y := (j - 10) * 0.3
    writeln(x asString(0, 1), ",", y asString(0, 1), ",", ((x * x + y * y) sqrt sin) asString(0, 4))
  )
)
