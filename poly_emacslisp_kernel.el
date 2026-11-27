;; emacs --script kernel.el
(dotimes (i 21)
  (dotimes (j 21)
    (let ((x (* (- i 10) 0.3)) (y (* (- j 10) 0.3)))
      (princ (format "%.1f,%.1f,%.4f\n" x y (sin (sqrt (+ (* x x) (* y y)))))))))
