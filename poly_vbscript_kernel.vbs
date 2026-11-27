' cscript //nologo kernel.vbs
For i = 0 To 20
  For j = 0 To 20
    x = (i - 10) * 0.3: y = (j - 10) * 0.3
    WScript.Echo FormatNumber(x, 1, -1, 0, 0) & "," & FormatNumber(y, 1, -1, 0, 0) & "," & FormatNumber(Sin(Sqr(x * x + y * y)), 4, -1, 0, 0)
  Next
Next
