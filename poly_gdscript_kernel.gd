extends SceneTree
func _init():
	for i in range(21):
		for j in range(21):
			var x := (i - 10) * 0.3
			var y := (j - 10) * 0.3
			print("%.1f,%.1f,%.4f" % [x, y, sin(sqrt(x * x + y * y))])
	quit()
