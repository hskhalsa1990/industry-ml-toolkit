SET SERVEROUTPUT ON
BEGIN
  FOR i IN 0 .. 20 LOOP
    FOR j IN 0 .. 20 LOOP
      DECLARE x NUMBER := (i - 10) * 0.3; y NUMBER := (j - 10) * 0.3;
      BEGIN
        DBMS_OUTPUT.PUT_LINE(TO_CHAR(x, 'FM990.0') || ',' || TO_CHAR(y, 'FM990.0') || ',' ||
                             TO_CHAR(SIN(SQRT(x * x + y * y)), 'FM0.0000'));
      END;
    END LOOP;
  END LOOP;
END;
/
