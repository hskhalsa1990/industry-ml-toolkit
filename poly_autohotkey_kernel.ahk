out := ""
Loop 21 {
  i := A_Index - 11
  Loop 21 {
    j := A_Index - 11
    x := i * 0.3, y := j * 0.3
    out .= Format("{:.1f},{:.1f},{:.4f}`n", x, y, Sin(Sqrt(x*x + y*y)))
  }
}
FileAppend(out, "*")
