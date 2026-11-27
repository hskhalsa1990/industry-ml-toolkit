for i = 0, 20 do
  for j = 0, 20 do
    local x, y = (i - 10) * 0.3, (j - 10) * 0.3
    print(string.format("%.1f,%.1f,%.4f", x, y, math.sin(math.sqrt(x * x + y * y))))
  end
end
