package {
  import flash.display.Sprite;
  public class Kernel extends Sprite {
    public function Kernel() {
      for (var i:int = 0; i < 21; i++)
        for (var j:int = 0; j < 21; j++) {
          var x:Number = (i - 10) * 0.3, y:Number = (j - 10) * 0.3;
          var z:Number = Math.sin(Math.sqrt(x * x + y * y));
          trace(x.toFixed(1) + "," + y.toFixed(1) + "," + z.toFixed(4));
        }
    }
  }
}
