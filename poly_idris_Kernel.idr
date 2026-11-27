module Kernel
import Data.List

fmt : Nat -> Double -> String
fmt d v = let p = pow 10.0 (cast d)
              n = cast {to=Integer} (v * p + (if v < 0 then -0.5 else 0.5))
              neg = n < 0
              a = abs n
              ip = a `div` (cast p)
              fp = a `mod` (cast p)
              pad = pack (replicate (minus d (length (unpack (show fp)))) '0')
          in (if neg then "-" else "") ++ show ip ++ "." ++ pad ++ show fp

main : IO ()
main = for_ [0 .. 20] $ \i => for_ [0 .. 20] $ \j =>
  let x = cast (i - 10) * 0.3
      y = cast (j - 10) * 0.3
  in putStrLn (fmt 1 x ++ "," ++ fmt 1 y ++ "," ++ fmt 4 (sin (sqrt (x*x + y*y))))
