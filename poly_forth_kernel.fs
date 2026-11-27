\ gforth kernel.fs -e bye
: row ( i j -- )
  10 - s>f 0.3e f*  10 - s>f 0.3e f*          \ ( f: y x ) after swap below
  ;
: kernel
  21 0 do 21 0 do
    i 10 - s>f 0.3e f*   j 10 - s>f 0.3e f*     \ f: x y
    fover 1 set-precision f. [char] , emit
    fdup  f.            [char] , emit
    fdup f* fswap fdup f* f+ fsqrt fsin 4 set-precision f. cr
  loop loop ;
kernel
