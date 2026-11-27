-module(kernel).
-export([main/0]).
main() ->
    [begin
         X = (I - 10) * 0.3, Y = (J - 10) * 0.3,
         io:format("~.1f,~.1f,~.4f~n", [X, Y, math:sin(math:sqrt(X * X + Y * Y))])
     end || I <- lists:seq(0, 20), J <- lists:seq(0, 20)],
    ok.
