; Generic Lisp (works in CLISP / ECL / SBCL). See also commonlisp/ and scheme/.
(loop for i from 0 to 20 do
  (loop for j from 0 to 20 do
    (let* ((x (* (- i 10) 0.3d0)) (y (* (- j 10) 0.3d0)))
      (format t "~,1F,~,1F,~,4F~%" x y (sin (sqrt (+ (* x x) (* y y))))))))
