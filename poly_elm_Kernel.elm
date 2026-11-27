module Kernel exposing (main)
import Html exposing (text)

round1 : Float -> String
round1 v = String.fromFloat (toFloat (round (v * 10)) / 10)

round4 : Float -> String
round4 v = String.fromFloat (toFloat (round (v * 10000)) / 10000)

row : Int -> Int -> String
row i j =
    let x = toFloat (i - 10) * 0.3
        y = toFloat (j - 10) * 0.3
    in round1 x ++ "," ++ round1 y ++ "," ++ round4 (sin (sqrt (x * x + y * y)))

main = text (String.join "\n" (List.concatMap (\i -> List.map (row i) (List.range 0 20)) (List.range 0 20)))
