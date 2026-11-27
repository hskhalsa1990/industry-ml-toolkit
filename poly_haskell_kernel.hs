import Text.Printf (printf)

main :: IO ()
main = mapM_ row [ (i, j) | i <- [0 .. 20 :: Int], j <- [0 .. 20 :: Int] ]
  where
    row (i, j) = let x = fromIntegral (i - 10) * 0.3 :: Double
                     y = fromIntegral (j - 10) * 0.3 :: Double
                 in printf "%.1f,%.1f,%.4f\n" x y (sin (sqrt (x * x + y * y)))
