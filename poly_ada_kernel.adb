with Ada.Text_IO, Ada.Float_Text_IO, Ada.Numerics.Elementary_Functions;
use Ada.Text_IO, Ada.Float_Text_IO, Ada.Numerics.Elementary_Functions;
procedure Kernel is
   X, Y, Z : Float;
begin
   for I in 0 .. 20 loop
      for J in 0 .. 20 loop
         X := Float (I - 10) * 0.3; Y := Float (J - 10) * 0.3;
         Z := Sin (Sqrt (X * X + Y * Y));
         Put (X, Fore => 1, Aft => 1, Exp => 0); Put (",");
         Put (Y, Fore => 1, Aft => 1, Exp => 0); Put (",");
         Put (Z, Fore => 1, Aft => 4, Exp => 0); New_Line;
      end loop;
   end loop;
end Kernel;
