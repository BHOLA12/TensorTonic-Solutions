#include <cuda_runtime.h>
#include <math.h>

__global__ void softmax_kernel(
    const float* input,
    float* output,
    int N
) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;

    if (i < N) {

        float max_val = input[0];

        // Find maximum
        for (int j = 1; j < N; j++) {
            max_val = fmaxf(max_val, input[j]);
        }

        // Calculate denominator
        float sum = 0.0f;

        for (int j = 0; j < N; j++) {
            sum += expf(input[j] - max_val);
        }

        // Calculate softmax
        output[i] = expf(input[i] - max_val) / sum;
    }
}

extern "C" void solve(
    const float* input,
    float* output,
    int N
) {
    int threads = 256;
    int blocks = (N + threads - 1) / threads;

    softmax_kernel<<<blocks, threads>>>(input, output, N);

    cudaDeviceSynchronize();
}