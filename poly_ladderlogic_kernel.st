(* PLC code. Pure ladder rungs cannot loop over a grid, so the equivalent IEC 61131-3
   Structured Text is given; vendors (CODESYS, TwinCAT) can also show it as ladder. *)
PROGRAM Kernel
VAR
    i, j : INT;
    x, y, z : REAL;
    surface : ARRAY[0..20, 0..20] OF REAL;
    run : BOOL;
END_VAR
IF run THEN
    FOR i := 0 TO 20 DO
        FOR j := 0 TO 20 DO
            x := INT_TO_REAL(i - 10) * 0.3;
            y := INT_TO_REAL(j - 10) * 0.3;
            surface[i, j] := SIN(SQRT(x * x + y * y));
        END_FOR
    END_FOR
END_IF
END_PROGRAM
