MODULE Kernel;
FROM RealMath IMPORT sin, sqrt;
FROM STextIO IMPORT WriteLn, WriteString;
FROM SRealIO IMPORT WriteFixed;
VAR i, j : INTEGER; x, y : REAL;
BEGIN
  FOR i := 0 TO 20 DO
    FOR j := 0 TO 20 DO
      x := FLOAT(i - 10) * 0.3; y := FLOAT(j - 10) * 0.3;
      WriteFixed(x, 1, 0); WriteString(","); WriteFixed(y, 1, 0); WriteString(",");
      WriteFixed(sin(sqrt(x*x + y*y)), 4, 0); WriteLn
    END
  END
END Kernel.
