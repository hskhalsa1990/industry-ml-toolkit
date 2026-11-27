⍝ Dyalog APL: 21x21 grid, z = sin(sqrt(x*x + y*y))
a←0.3×¯10+⍳21 ⋄ a←0.3×(⍳21)-11
x←a∘.+0×a ⋄ y←(0×a)∘.+⍉a∘.+0×a
z←1○((x*2)+(y*2))*0.5
⎕←⍉↑(,x)(,y)(,z)
