// Processing: computes the same grid and draws it as a rotating 3D surface (P3D).
float[][] z = new float[21][21];
void setup() {
  size(600, 400, P3D);
  for (int i = 0; i < 21; i++) for (int j = 0; j < 21; j++) {
    float x = (i - 10) * 0.3, y = (j - 10) * 0.3;
    z[i][j] = sin(sqrt(x * x + y * y));
    println(nf(x, 0, 1) + "," + nf(y, 0, 1) + "," + nf(z[i][j], 0, 4));
  }
}
void draw() {
  background(255); translate(width / 2, height / 2 + 40); rotateX(1.0); rotateZ(frameCount * 0.01);
  noFill(); stroke(30, 90, 180);
  for (int i = 0; i < 20; i++) { beginShape(TRIANGLE_STRIP);
    for (int j = 0; j < 21; j++) { vertex((i - 10) * 15, (j - 10) * 15, z[i][j] * 60); vertex((i - 9) * 15, (j - 10) * 15, z[i + 1][j] * 60); }
    endShape(); }
}
