package main

import (
	"fmt"
	"math"
)

func main() {
	for i := 0; i < 21; i++ {
		for j := 0; j < 21; j++ {
			x, y := float64(i-10)*0.3, float64(j-10)*0.3
			fmt.Printf("%.1f,%.1f,%.4f\n", x, y, math.Sin(math.Hypot(x, y)))
		}
	}
}
