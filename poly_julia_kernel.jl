using Printf
for i in 0:20, j in 0:20
    x, y = (i - 10) * 0.3, (j - 10) * 0.3
    @printf("%.1f,%.1f,%.4f\n", x, y, sin(sqrt(x^2 + y^2)))
end
