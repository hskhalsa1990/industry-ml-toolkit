NB. J: 21x21 grid; z = sin(sqrt(x^2 + y^2))
a =: 0.3 * i: 10
x =: a +/ 0 * a
y =: (0 * a) +/ a
z =: 1 o. %: (*: x) + *: y
echo 1j4 ": ,. ,z
