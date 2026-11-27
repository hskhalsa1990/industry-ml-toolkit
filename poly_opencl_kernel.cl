// Device code. A host program (C/Python pyopencl) enqueues it with a 21x21 global size.
__kernel void surface(__global float *z) {
    int i = get_global_id(0), j = get_global_id(1);
    float x = (i - 10) * 0.3f, y = (j - 10) * 0.3f;
    z[i * 21 + j] = sin(sqrt(x * x + y * y));
}
