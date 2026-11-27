from math import sin, sqrt

fn main():
    for i in range(21):
        for j in range(21):
            var x = (i - 10) * 0.3
            var y = (j - 10) * 0.3
            print(String(round(x, 1)) + "," + String(round(y, 1)) + "," + String(round(sin(sqrt(x * x + y * y)), 4)))
