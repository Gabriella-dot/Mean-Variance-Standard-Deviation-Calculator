import numpy as np
from pprint import pprint

def calculate(input_list):
    if len(input_list) != 9:
        raise ValueError("List must contain nine numbers.")
    
    matrix = np.array(input_list).reshape(3, 3)

    mean = [matrix.mean(axis=0).tolist(),
            matrix.mean(axis=1).tolist(),
            matrix.mean().item()]

    variance = [matrix.var(axis=0).tolist(),
                matrix.var(axis=1).tolist(),
                matrix.var().item()]

    std_dev = [matrix.std(axis=0).tolist(),
               matrix.std(axis=1).tolist(),
               matrix.std().item()]

    max_val = [matrix.max(axis=0).tolist(),
               matrix.max(axis=1).tolist(),
               matrix.max().item()]

    min_val = [matrix.min(axis=0).tolist(),
               matrix.min(axis=1).tolist(),
               matrix.min().item()]

    total = [matrix.sum(axis=0).tolist(),
             matrix.sum(axis=1).tolist(),
             matrix.sum().item()]

    result = {
        'mean': mean,
        'variance': variance,
        'standard deviation': std_dev,
        'max': max_val,
        'min': min_val,
        'sum': total
    }

    return result

# Run and pretty-print the output
result = calculate([1, 2, 3, 4, 5, 6, 7, 8, 9])
pprint(result)

