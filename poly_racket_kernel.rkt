#lang racket
(require racket/math racket/format)
(for* ([i 21] [j 21])
  (define x (* (- i 10) 0.3)) (define y (* (- j 10) 0.3))
  (printf "~a,~a,~a\n" (~r x #:precision 1) (~r y #:precision 1) (~r (sin (sqrt (+ (* x x) (* y y)))) #:precision 4)))
