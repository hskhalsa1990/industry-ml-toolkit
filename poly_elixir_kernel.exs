for i <- 0..20, j <- 0..20 do
  x = (i - 10) * 0.3
  y = (j - 10) * 0.3
  z = :math.sin(:math.sqrt(x * x + y * y))
  IO.puts(:io_lib.format("~.1f,~.1f,~.4f", [x, y, z]) |> IO.iodata_to_binary())
end
