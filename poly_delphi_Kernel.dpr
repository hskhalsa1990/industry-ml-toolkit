program Kernel;
{$APPTYPE CONSOLE}
uses SysUtils, Math;
var i, j: Integer; x, y: Double; fs: TFormatSettings;
begin
  fs := TFormatSettings.Invariant;
  for i := 0 to 20 do
    for j := 0 to 20 do begin
      x := (i - 10) * 0.3; y := (j - 10) * 0.3;
      WriteLn(Format('%.1f,%.1f,%.4f', [x, y, Sin(Sqrt(x*x + y*y))], fs));
    end;
end.
