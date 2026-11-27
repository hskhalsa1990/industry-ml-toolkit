:- initialization(main).
main :-
    forall(between(0, 20, I),
      forall(between(0, 20, J),
        ( X is (I - 10) * 0.3, Y is (J - 10) * 0.3,
          Z is sin(sqrt(X * X + Y * Y)),
          format("~1f,~1f,~4f~n", [X, Y, Z]) ))),
    halt.
