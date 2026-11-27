fn main() {
    for i in 0..21 {
        for j in 0..21 {
            let x = (i as f64 - 10.0) * 0.3;
            let y = (j as f64 - 10.0) * 0.3;
            println!("{:.1},{:.1},{:.4}", x, y, x.hypot(y).sin());
        }
    }
}
