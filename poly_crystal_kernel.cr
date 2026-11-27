21.times do |i|
  21.times do |j|
    x = (i - 10) * 0.3
    y = (j - 10) * 0.3
    puts "%.1f,%.1f,%.4f" % {x, y, Math.sin(Math.sqrt(x * x + y * y))}
  end
end
