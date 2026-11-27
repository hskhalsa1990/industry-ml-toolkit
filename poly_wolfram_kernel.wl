(* wolframscript -file kernel.wl *)
Do[Print[NumberForm[(i - 10)*0.3, {3, 1}], ",", NumberForm[(j - 10)*0.3, {3, 1}], ",",
         NumberForm[Sin[Sqrt[((i - 10)*0.3)^2 + ((j - 10)*0.3)^2]], {5, 4}]],
   {i, 0, 20}, {j, 0, 20}];
Plot3D[Sin[Sqrt[x^2 + y^2]], {x, -3, 3}, {y, -3, 3}]   (* interactive 3D in a notebook *)
