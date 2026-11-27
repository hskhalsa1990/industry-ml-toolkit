let () =
  for i = 0 to 20 do
    for j = 0 to 20 do
      let x = float_of_int (i - 10) *. 0.3 and y = float_of_int (j - 10) *. 0.3 in
      Printf.printf "%.1f,%.1f,%.4f\n" x y (sin (sqrt (x *. x +. y *. y)))
    done
  done
