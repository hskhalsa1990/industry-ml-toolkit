# Scratch kernel (blocks)

Scratch is visual, so there is no text source. Build this script in the editor (scratch.mit.edu):

```
when green flag clicked
delete all of [out v]
set [i v] to (0)
repeat (21)
  set [j v] to (0)
  repeat (21)
    set [x v] to ((i) - (10)) * (0.3)
    set [y v] to ((j) - (10)) * (0.3)
    set [z v] to ([sin v] of ([sqrt v] of (((x) * (x)) + ((y) * (y)))))
    add (join (x) (join [,] (join (y) (join [,] (z))))) to [out v]
    change [j v] by (1)
  end
  change [i v] by (1)
end
```
Scratch's `sin` block works in **degrees**; convert with `(r) * (57.29578)` first.
Tick the `out` list monitor to see all 441 rows; use the Pen extension to plot them.
