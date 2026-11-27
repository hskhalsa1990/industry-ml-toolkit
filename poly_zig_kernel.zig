const std = @import("std");
pub fn main() void {
    var i: i32 = 0;
    while (i < 21) : (i += 1) {
        var j: i32 = 0;
        while (j < 21) : (j += 1) {
            const x = @as(f64, @floatFromInt(i - 10)) * 0.3;
            const y = @as(f64, @floatFromInt(j - 10)) * 0.3;
            std.debug.print("{d:.1},{d:.1},{d:.4}\n", .{ x, y, @sin(@sqrt(x * x + y * y)) });
        }
    }
}
