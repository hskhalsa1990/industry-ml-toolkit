;; wat2wasm kernel.wat -o kernel.wasm ; load with:
;;   WebAssembly.instantiate(bytes,{m:{sin:Math.sin,sqrt:Math.sqrt}}).then(r=>r.instance.exports.z(i,j))
(module
  (import "m" "sin"  (func $sin  (param f64) (result f64)))
  (import "m" "sqrt" (func $sqrt (param f64) (result f64)))
  (func (export "z") (param $i i32) (param $j i32) (result f64)
    (local $x f64) (local $y f64)
    (local.set $x (f64.mul (f64.convert_i32_s (i32.sub (local.get $i) (i32.const 10))) (f64.const 0.3)))
    (local.set $y (f64.mul (f64.convert_i32_s (i32.sub (local.get $j) (i32.const 10))) (f64.const 0.3)))
    (call $sin (call $sqrt (f64.add (f64.mul (local.get $x) (local.get $x))
                                    (f64.mul (local.get $y) (local.get $y)))))))
