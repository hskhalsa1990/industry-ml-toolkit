(dotimes (i 21)
  (dotimes (j 21)
    (let ((x (* (- i 10) 0.3d0)) (y (* (- j 10) 0.3d0)))
      (format t "~,1F,~,1F,~,4F~%" x y (sin (sqrt (+ (* x x) (* y y))))))))
