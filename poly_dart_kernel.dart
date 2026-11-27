import 'dart:math';
void main() {
  for (var i = 0; i < 21; i++) {
    for (var j = 0; j < 21; j++) {
      final x = (i - 10) * 0.3, y = (j - 10) * 0.3;
      print('${x.toStringAsFixed(1)},${y.toStringAsFixed(1)},${sin(sqrt(x * x + y * y)).toStringAsFixed(4)}');
    }
  }
}
