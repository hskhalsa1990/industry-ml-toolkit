package main
import "core:fmt"
import "core:math"

main :: proc() {
	for i in 0..<21 {
		for j in 0..<21 {
			x := f64(i - 10) * 0.3
			y := f64(j - 10) * 0.3
			fmt.printf("%.1f,%.1f,%.4f\n", x, y, math.sin(math.sqrt(x * x + y * y)))
		}
	}
}
