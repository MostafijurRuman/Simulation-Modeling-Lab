from scipy import stats
import matplotlib.pyplot as plt


def linear_congruent_method(seed, a, c, m, count):
    random_numbers = []
    x = seed

    for _ in range(count):
        x = (a * x + c) % m
        random_numbers.append(x / m)  # Normalize to [0, 1)

    return random_numbers


def test_uniformity(random_numbers):
    # KS test against theoretical uniform distribution
    ks_statistic, p_value = stats.kstest(random_numbers, 'uniform')

    return {
        'ks_statistic': ks_statistic,
        'p_value': p_value,
        'uniform': p_value > 0.05
    }


# Parameters for Linear Congruential Generator
seed = 42
a = 1103515245
c = 12345
m = 2**31
count = 10000

# Generate random numbers
random_nums = linear_congruent_method(seed, a, c, m, count)

# Test uniformity
frequencies = test_uniformity(random_nums)

# Print results
print("Linear Congruential Method - Random Number Generation")
print("=" * 53)

print(f"\nFirst 10 random numbers:\n{random_nums[:10]}")

print("\nUniformity Test:")
print(f"KS Statistic: {frequencies['ks_statistic']:.6f}")
print(f"P-value: {frequencies['p_value']:.6f}")
print(f"Passes Uniformity Test (p > 0.05): {frequencies['uniform']}")

print(f"\nExpected frequency per bin: {count / 10}")

# Visualization
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))

# Histogram
ax1.hist(random_nums, bins=10, edgecolor='black', alpha=0.7)

ax1.set_xlabel('Value')
ax1.set_ylabel('Frequency')
ax1.set_title('Histogram of Generated Random Numbers')

ax1.axhline(
    y=count / 10,
    color='r',
    linestyle='--',
    label='Expected'
)

ax1.legend()

# Scatter plot
ax2.scatter(
    random_nums[:1000],
    random_nums[1:1001],
    alpha=0.5,
    s=1
)

ax2.set_xlabel('X(n)')
ax2.set_ylabel('X(n+1)')
ax2.set_title('Scatter Plot of Successive Values')

plt.tight_layout()
plt.show()