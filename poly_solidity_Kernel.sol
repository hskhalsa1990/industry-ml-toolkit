// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;
/// The EVM has no floating point or trig: values are int256 scaled by 1e6 and sin is a Taylor series.
contract Kernel {
    int256 constant S = 1e6;
    function isqrt(uint256 n) internal pure returns (uint256 r) {
        if (n == 0) return 0; r = n; uint256 k = (n / 2) + 1;
        while (k < r) { r = k; k = (n / k + k) / 2; }
    }
    function sinFx(int256 x) internal pure returns (int256 s) {   // x scaled 1e6, |x| < ~5
        int256 t = x; s = x;
        for (int256 k = 1; k < 9; k++) { t = -t * x / S * x / S / ((2 * k) * (2 * k + 1)); s += t; }
    }
    /// Returns [x*1e6, y*1e6, z*1e6] rows.
    function surface() external pure returns (int256[3][441] memory out) {
        for (uint256 i = 0; i < 21; i++) for (uint256 j = 0; j < 21; j++) {
            int256 x = (int256(i) - 10) * 300000; int256 y = (int256(j) - 10) * 300000;
            uint256 r = isqrt(uint256((x * x + y * y) / int256(S)) * uint256(S) );   // sqrt scaled 1e6
            out[i * 21 + j] = [x, y, sinFx(int256(r))];
        }
    }
}
