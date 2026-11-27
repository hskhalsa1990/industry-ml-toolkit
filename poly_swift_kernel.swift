import Foundation
for i in 0...20 {
    for j in 0...20 {
        let x = Double(i - 10) * 0.3, y = Double(j - 10) * 0.3
        print(String(format: "%.1f,%.1f,%.4f", x, y, sin(sqrt(x * x + y * y))))
    }
}
