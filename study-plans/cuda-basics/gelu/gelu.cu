#include <cuda_runtime.h>
#include <math.h>

__global__ void gelu_kernel(
    const float* input,
    float* output,
    int N
) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;

    if (i < N) {

        float x = input[i];

        output[i] = (x / 2.0f) *
                    (1.0f + erff(x / sqrtf(2.0f)));
    }
}

extern "C" void solve(
    const float* input,
    float* output,
    int N
) {
    int threads = 256;
    int blocks = (N + threads - 1) / threads;

    gelu_kernel<<<blocks, threads>>>(input, output, N);

    cudaDeviceSynchronize();
}