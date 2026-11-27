program Kernel;
var i, j: integer; x, y: double;
begin
  for i := 0 to 20 do
    for j := 0 to 20 do begin
      x := (i - 10) * 0.3; y := (j - 10) * 0.3;
      writeln(x:0:1, ',', y:0:1, ',', sin(sqrt(x*x + y*y)):0:4);
    end;
end.
