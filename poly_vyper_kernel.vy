# pragma version ^0.4.0
# The EVM has no floating point: int256 scaled by 1e6, Taylor series for sin.
S: constant(int256) = 1000000

@internal
@pure
def _isqrt(n: uint256) -> uint256:
    if n == 0:
        return 0
    r: uint256 = n
    k: uint256 = n // 2 + 1
    for _: uint256 in range(128):
        if k >= r:
            break
        r = k
        k = (n // k + k) // 2
    return r

@internal
@pure
def _sin(x: int256) -> int256:
    t: int256 = x
    s: int256 = x
    for k: int256 in range(1, 9):
        t = -t * x // S * x // S // ((2 * k) * (2 * k + 1))
        s += t
    return s

@external
@pure
def cell(i: int256, j: int256) -> int256:
    x: int256 = (i - 10) * 300000
    y: int256 = (j - 10) * 300000
    r: uint256 = self._isqrt(convert((x * x + y * y) // S, uint256) * convert(S, uint256))
    return self._sin(convert(r, int256))
