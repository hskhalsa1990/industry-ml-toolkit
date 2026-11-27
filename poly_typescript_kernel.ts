for (let i: number = 0; i < 21; i++) {
  for (let j: number = 0; j < 21; j++) {
    const x: number = (i - 10) * 0.3, y: number = (j - 10) * 0.3;
    console.log(`${x.toFixed(1)},${y.toFixed(1)},${Math.sin(Math.hypot(x, y)).toFixed(4)}`);
  }
}
