-- ghdl -a kernel.vhd && ghdl -e kernel && ghdl -r kernel
library ieee; use ieee.math_real.all; use std.textio.all;
entity kernel is end entity;
architecture sim of kernel is
  function fmt(v : real; d : natural) return string is
    variable n : integer := integer(abs(v) * 10.0**d);
    variable s : string(1 to 12); variable f : string(1 to 1);
  begin return integer'image(n); end function;
begin
  process
    variable l : line; variable x, y : real;
  begin
    for i in 0 to 20 loop for j in 0 to 20 loop
      x := real(i - 10) * 0.3; y := real(j - 10) * 0.3;
      write(l, real'image(x) & "," & real'image(y) & "," & real'image(sin(sqrt(x * x + y * y))));
      writeline(output, l);
    end loop; end loop;
    wait;
  end process;
end architecture;
