Imports System
Imports System.Globalization
Module Kernel
    Sub Main()
        For i As Integer = 0 To 20
            For j As Integer = 0 To 20
                Dim x As Double = (i - 10) * 0.3, y As Double = (j - 10) * 0.3
                Console.WriteLine(String.Format(CultureInfo.InvariantCulture, "{0:F1},{1:F1},{2:F4}", x, y, Math.Sin(Math.Sqrt(x * x + y * y))))
            Next
        Next
    End Sub
End Module
