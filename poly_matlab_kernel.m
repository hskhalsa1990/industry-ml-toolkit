[i, j] = ndgrid(0:20, 0:20);
x = (i - 10) * 0.3;  y = (j - 10) * 0.3;
z = sin(sqrt(x.^2 + y.^2));
fprintf('%.1f,%.1f,%.4f\n', [x(:)'; y(:)'; z(:)']);
surf(x, y, z); title('MATLAB kernel surface');
