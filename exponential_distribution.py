import numpy as np
from scipy.stats import expon
import matplotlib.pyplot as plt

# Generate 10000 exponentially distributed random numbers
# using inverse transformation method

n = 10000
lambda_param = 1.0  # rate parameter

uniform_random = np.random.uniform(0, 1, n)

exponential_random = -np.log(uniform_random) / lambda_param

# Plot histogram
plt.figure(figsize=(10, 6))

plt.hist(
    exponential_random,
    bins=50,
    density=True,
    alpha=0.7,
    color='blue',
    edgecolor='black',
    label='Generated Data'
)

# Fit and plot theoretical distribution
x = np.linspace(0, max(exponential_random), 1000)

pdf = expon.pdf(x, scale=1/lambda_param)

plt.plot(
    x,
    pdf,
    'r-',
    linewidth=2,
    label='Theoretical Distribution'
)

# Labels and legend
plt.xlabel('Value')
plt.ylabel('Probability Density')

plt.title(
    f'Histogram of {n} Exponentially Distributed Random Numbers'
)

plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()