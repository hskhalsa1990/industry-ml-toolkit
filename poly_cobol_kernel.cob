       IDENTIFICATION DIVISION.
       PROGRAM-ID. KERNEL.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
       01 I   PIC S99.
       01 J   PIC S99.
       01 X   COMP-2.
       01 Y   COMP-2.
       01 Z   COMP-2.
       01 XE  PIC -9.9.
       01 YE  PIC -9.9.
       01 ZE  PIC -9.9999.
       PROCEDURE DIVISION.
           PERFORM VARYING I FROM 0 BY 1 UNTIL I > 20
             PERFORM VARYING J FROM 0 BY 1 UNTIL J > 20
               COMPUTE X = (I - 10) * 0.3
               COMPUTE Y = (J - 10) * 0.3
               COMPUTE Z = FUNCTION SIN(FUNCTION SQRT(X * X + Y * Y))
               MOVE X TO XE
               MOVE Y TO YE
               MOVE Z TO ZE
               DISPLAY FUNCTION TRIM(XE) "," FUNCTION TRIM(YE) ","
                       FUNCTION TRIM(ZE)
             END-PERFORM
           END-PERFORM.
           STOP RUN.
