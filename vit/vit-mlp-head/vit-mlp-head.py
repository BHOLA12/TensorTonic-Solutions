import torch

def classification_head(encoder_output: torch.Tensor, W_head: torch.Tensor, eps: float = 1e-6) -> torch.Tensor:
   
    h = encoder_output[:, 0, :]

    
    mu = h.mean(dim=-1, keepdim=True)
    var = h.var(dim=-1, unbiased=False, keepdim=True)

    
    h_hat = (h - mu) / torch.sqrt(var + eps)


    logits = torch.matmul(h_hat, W_head.to(dtype=h_hat.dtype))

   
    return logits.to(dtype=encoder_output.dtype)