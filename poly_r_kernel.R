g <- expand.grid(j = 0:20, i = 0:20)
x <- (g$i - 10) * 0.3; y <- (g$j - 10) * 0.3
z <- sin(sqrt(x^2 + y^2))
cat(sprintf("%.1f,%.1f,%.4f", x, y, z), sep = "\n")
persp(matrix(z, 21), theta = 30, phi = 30, col = "lightblue")   # base-R 3D surface
