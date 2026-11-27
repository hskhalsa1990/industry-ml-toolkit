module Main where
import Prelude
import Data.Array (range)
import Data.Foldable (for_)
import Data.Int (toNumber)
import Data.Number (sin, sqrt)
import Data.Number.Format (fixed, toStringWith)
import Effect (Effect)
import Effect.Console (log)

main :: Effect Unit
main = for_ (range 0 20) \i -> for_ (range 0 20) \j -> do
  let x = toNumber (i - 10) * 0.3
      y = toNumber (j - 10) * 0.3
  log (toStringWith (fixed 1) x <> "," <> toStringWith (fixed 1) y <> "," <> toStringWith (fixed 4) (sin (sqrt (x * x + y * y))))
