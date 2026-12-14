import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:

    data = np.array(x, dtype=float)

    n = len(data)
    mean = np.mean(data)

    sample_std = np.sqrt(
        np.sum((data - mean)**2) / (n - 1)
    )

    if sample_std == 0:
        if mean == mu0:
            return 0.0
        return float(np.inf if mean > mu0 else -np.inf)

    if mean == mu0:
        return 0.0

    result = (mean - mu0) / (sample_std / np.sqrt(n))

    return float(result)