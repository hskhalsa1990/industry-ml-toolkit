<cfscript>
for (i = 0; i <= 20; i++) {
  for (j = 0; j <= 20; j++) {
    x = (i - 10) * 0.3; y = (j - 10) * 0.3;
    z = sin(sqr(x * x + y * y));
    writeOutput(numberFormat(x, "0.0") & "," & numberFormat(y, "0.0") & "," & numberFormat(z, "0.0000") & chr(10));
  }
}
</cfscript>
