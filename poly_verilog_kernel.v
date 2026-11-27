// iverilog -o k kernel.v && vvp k     (behavioural testbench; not synthesizable maths)
module kernel;
  integer i, j; real x, y;
  initial begin
    for (i = 0; i < 21; i = i + 1)
      for (j = 0; j < 21; j = j + 1) begin
        x = (i - 10) * 0.3; y = (j - 10) * 0.3;
        $display("%.1f,%.1f,%.4f", x, y, $sin($sqrt(x * x + y * y)));
      end
    $finish;
  end
endmodule
