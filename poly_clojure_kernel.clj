(doseq [i (range 21) j (range 21)]
  (let [x (* (- i 10) 0.3) y (* (- j 10) 0.3)]
    (println (format "%.1f,%.1f,%.4f" x y (Math/sin (Math/sqrt (+ (* x x) (* y y))))))))
