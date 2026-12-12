#include <cuda_runtime.h>

__global__ void relu_kernel(const float* input, float* output, int N) {

    // Calculate global thread index
    int i = blockIdx.x * blockDim.x + threadIdx.x;

    if (i < N) {
        if (input[i] > 0.0f) {
            output[i] = input[i];
        }
        else {
            output[i] = 0.0f;
        }
    }
}

extern "C" void solve(const float* input, float* output, int N) {
    int threads = 256;
    int blocks = (N + threads - 1) / threads;
    relu_kernel<<<blocks, threads>>>(input, output, N);
    cudaDeviceSynchronize();
}