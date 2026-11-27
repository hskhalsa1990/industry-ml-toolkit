# LabVIEW kernel (block-diagram description)

LabVIEW programs are drawn, not typed, so there is no source file to ship here.
Build this block diagram in a new VI (`kernel.vi`):

1. **For Loop** `i` (N = 21) containing a second **For Loop** `j` (N = 21).
2. Inside: `x = (i - 10) * 0.3`, `y = (j - 10) * 0.3` using *Subtract* and *Multiply* nodes.
3. `Square Root(x*x + y*y)` -> **Sine** node (Numeric > Trigonometric) -> `z`.
4. **Format Into String** with `%.1f,%.1f,%.4f\n` wired to x, y, z.
5. Concatenate with a *shift register*; wire the final string to a **String Indicator**
   or to **Write to Text File**. A 3D Surface Graph (Controls > Graph > 3D) can plot `z` directly.
