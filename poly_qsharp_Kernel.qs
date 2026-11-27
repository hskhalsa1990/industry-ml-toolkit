import Std.Math.*;
import Std.Convert.*;
operation Main() : Unit {
    for i in 0..20 {
        for j in 0..20 {
            let x = IntAsDouble(i - 10) * 0.3;
            let y = IntAsDouble(j - 10) * 0.3;
            Message($"{x},{y},{Sin(Sqrt(x * x + y * y))}");
        }
    }
}
