fun f d v = Real.fmt (StringCvt.FIX (SOME d)) v
val _ = List.app (fn i => List.app (fn j =>
    let val x = Real.fromInt (i - 10) * 0.3 and y = Real.fromInt (j - 10) * 0.3
    in print (f 1 x ^ "," ^ f 1 y ^ "," ^ f 4 (Math.sin (Math.sqrt (x * x + y * y))) ^ "\n") end)
  (List.tabulate (21, fn j => j))) (List.tabulate (21, fn i => i))
