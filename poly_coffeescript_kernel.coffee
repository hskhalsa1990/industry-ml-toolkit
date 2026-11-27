for i in [0..20]
  for j in [0..20]
    x = (i - 10) * 0.3
    y = (j - 10) * 0.3
    console.log "#{x.toFixed 1},#{y.toFixed 1},#{Math.sin(Math.sqrt(x * x + y * y)).toFixed 4}"
