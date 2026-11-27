// build: nvcc kernel.cu -o kernel   (needs an NVIDIA GPU)
#include <cstdio>
#include <cmath>
__global__ void surf(float *z) {
    int i = blockIdx.x * blockDim.x + threadIdx.x, j = blockIdx.y * blockDim.y + threadIdx.y;
    if (i < 21 && j < 21) { float x = (i - 10) * 0.3f, y = (j - 10) * 0.3f; z[i * 21 + j] = sinf(sqrtf(x * x + y * y)); }
}
int main() {
    float *d, h[441]; cudaMalloc(&d, sizeof h);
    surf<<<dim3(3, 3), dim3(8, 8)>>>(d);
    cudaMemcpy(h, d, sizeof h, cudaMemcpyDeviceToHost);
    for (int i = 0; i < 21; i++) for (int j = 0; j < 21; j++)
        printf("%.1f,%.1f,%.4f\n", (i - 10) * 0.3, (j - 10) * 0.3, h[i * 21 + j]);
    cudaFree(d);
}
