def maxpool_forward(X: list, pool_size: int, stride: int) -> list:
    """
    Returns the maximum value from every pooling window.
    """
    H_out = (len(X) - pool_size) // stride + 1
    W_out = (len(X[0]) - pool_size) // stride + 1
    
    # Output matrix ko 0 se initialize karo
    out = [[0 for _ in range(W_out)] for _ in range(H_out)]
    
    # Step 2: Har output position (i, j) ke liye window slide karo
    for i in range(H_out):
        for j in range(W_out):
            max_val = float('-inf')  # Negative values handle karne ke liye -infinity
            
            # p x p window ke andar maximum dhoondo
            for a in range(pool_size):
                for b in range(pool_size):
                    val = X[i * stride + a][j * stride + b]
                    if val > max_val:
                        max_val = val
                        
            out[i][j] = max_val
            
    return out
    