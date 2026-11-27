Sub Kernel()
    Dim i As Long, j As Long, x As Double, y As Double
    For i = 0 To 20
        For j = 0 To 20
            x = (i - 10) * 0.3: y = (j - 10) * 0.3
            Cells(i * 21 + j + 1, 1) = Format(x, "0.0")
            Cells(i * 21 + j + 1, 2) = Format(y, "0.0")
            Cells(i * 21 + j + 1, 3) = Format(Sin(Sqr(x * x + y * y)), "0.0000")
        Next j
    Next i
End Sub
