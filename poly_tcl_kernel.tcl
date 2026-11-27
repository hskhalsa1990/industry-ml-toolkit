for {set i 0} {$i <= 20} {incr i} {
    for {set j 0} {$j <= 20} {incr j} {
        set x [expr {($i - 10) * 0.3}]; set y [expr {($j - 10) * 0.3}]
        puts [format "%.1f,%.1f,%.4f" $x $y [expr {sin(sqrt($x*$x + $y*$y))}]]
    }
}
