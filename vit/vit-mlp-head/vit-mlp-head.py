import torch

def classification_head(encoder_output: torch.Tensor, W_head: torch.Tensor, eps: float = 1e-6) -> torch.Tensor:
    # 1. Position zero ([CLS] token) select karein -> shape: (B, D)
    h = encoder_output[:, 0, :]

    # 2. Mean aur biased variance (1/D) embedding dimension (dim=-1) par
    mu = h.mean(dim=-1, keepdim=True)
    var = h.var(dim=-1, unbiased=False, keepdim=True)

    # 3. Normalize (LayerNorm without affine parameters)
    h_hat = (h - mu) / torch.sqrt(var + eps)

    # 4. Matrix multiplication with W_head -> shape: (B, C)
    logits = torch.matmul(h_hat, W_head.to(dtype=h_hat.dtype))

    # Ensure output dtype matches encoder_output
    return logits.to(dtype=encoder_output.dtype)