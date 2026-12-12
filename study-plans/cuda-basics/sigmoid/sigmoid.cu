#include <cuda_runtime.h>
#include <math.h>

__global__ void sigmoid_kernel(const float* input, float* output, int N) {
    // Store N element-wise results in output; this kernel returns no value.
        double e= 2.71828;
        int i = blockIdx.x * blockDim.x + threadIdx.x;
        double expo=1.0f+pow(e,-1*input[i]);
        output[i]=1.0f/expo;
}

extern "C" void solve(const float* input, float* output, int N) {
    int threads = 256;
    int blocks = (N + threads - 1) / threads;
    sigmoid_kernel<<<blocks, threads>>>(input, output, N);
    cudaDeviceSynchronize();
}