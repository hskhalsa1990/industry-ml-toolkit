# nix eval --raw --file kernel.nix
# Nix has no sin(); it has no floating-point math library, so the sine uses a Taylor series.
let
  pow = x: n: if n == 0 then 1.0 else x * pow x (n - 1);
  fact = n: if n <= 1 then 1.0 else n * fact (n - 1);
  sin' = x: builtins.foldl' (a: k: a + (if builtins.bitAnd k 1 == 1 then -1.0 else 1.0) * pow x (2 * k + 1) / fact (2 * k + 1)) 0.0 (builtins.genList (k: k) 12);
  sqrt' = v: builtins.foldl' (g: _: (g + v / g) / 2) (v + 1.0) (builtins.genList (k: k) 40);
  r2 = x: builtins.toString (builtins.floor (x * 10000 + 0.5)) ;
  rows = builtins.concatMap (i: builtins.genList (j:
    let x = (i - 10) * 0.3; y = (j - 10) * 0.3; rr = x * x + y * y;
        z = if rr == 0 then 0.0 else sin' (sqrt' rr);
    in "${builtins.toString x},${builtins.toString y},${builtins.toString z}") 21) (builtins.genList (i: i) 21);
in builtins.concatStringsSep "\n" rows
