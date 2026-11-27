class Kernel {
  static function f(v:Float, d:Int):String {
    var p = Math.pow(10, d);
    var s = Std.string(Math.round(v * p) / p);
    if (s.indexOf(".") < 0) s += ".";
    var dec = s.length - s.indexOf(".") - 1;
    while (dec++ < d) s += "0";
    return s;
  }
  static function main() {
    for (i in 0...21) for (j in 0...21) {
      var x = (i - 10) * 0.3, y = (j - 10) * 0.3;
      Sys.println(f(x, 1) + "," + f(y, 1) + "," + f(Math.sin(Math.sqrt(x * x + y * y)), 4));
    }
  }
}
