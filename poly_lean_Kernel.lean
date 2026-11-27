def fmt (d : Nat) (v : Float) : String :=
  let p := (10 : Float) ^ d.toFloat
  let n := (v.abs * p + 0.5).floor.toUInt64.toNat
  let ip := n / p.toUInt64.toNat
  let fp := toString (n % p.toUInt64.toNat)
  (if v < 0 && n != 0 then "-" else "") ++ toString ip ++ "." ++ ("".pushn '0' (d - fp.length)) ++ fp

def main : IO Unit := do
  for i in [0:21] do
    for j in [0:21] do
      let x := (Float.ofInt ((i : Int) - 10)) * 0.3
      let y := (Float.ofInt ((j : Int) - 10)) * 0.3
      IO.println s!"{fmt 1 x},{fmt 1 y},{fmt 4 (Float.sin (Float.sqrt (x*x + y*y)))}"
