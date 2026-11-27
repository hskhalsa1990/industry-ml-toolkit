for (let i = 0; i < 21; i++) {
  for (let j = 0; j < 21; j++) {
    const x = (i - 10) * 0.3, y = (j - 10) * 0.3;
    console.log(`${x.toFixed(1)},${y.toFixed(1)},${Math.sin(Math.hypot(x, y)).toFixed(4)}`);
  }
}
