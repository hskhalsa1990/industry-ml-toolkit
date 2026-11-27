program kernel
  implicit none
  integer :: i, j
  real(8) :: x, y
  do i = 0, 20
    do j = 0, 20
      x = (i - 10) * 0.3d0; y = (j - 10) * 0.3d0
      write (*, '(F0.1,",",F0.1,",",F0.4)') x, y, sin(sqrt(x*x + y*y))
    end do
  end do
end program kernel
