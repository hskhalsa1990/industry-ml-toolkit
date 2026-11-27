USING: formatting kernel math math.functions math.ranges sequences ;
IN: kernel-demo
: row ( i j -- )
    [ 10 - 0.3 * ] bi@ 2dup [ sq ] bi@ + sqrt sin
    "%.1f,%.1f,%.4f\n" printf ;
: main ( -- ) 21 [0..b) [ 21 [0..b) [ row ] with each ] each ;
MAIN: main
