for i in 0 .. 20 do
    for j in 0 .. 20 do
        let x = float (i - 10) * 0.3
        let y = float (j - 10) * 0.3
        printfn "%s" (System.String.Format(System.Globalization.CultureInfo.InvariantCulture,
                       "{0:F1},{1:F1},{2:F4}", x, y, sin (sqrt (x * x + y * y))))
