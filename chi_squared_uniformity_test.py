import random
from scipy.stats import chisquare
import matplotlib.pyplot as plt


def generate_random_numbers(n, seed=None):
    # Generate n random numbers between 0 and 1

    if seed is not None:
        random.seed(seed)

    return [random.random() for _ in range(n)]


def chi_squared_test(data, num_bins=10):
    # Create bins and count frequencies

    bins = [0] * num_bins

    for value in data:
        bin_index = int(value * num_bins)

        if bin_index == num_bins:
            bin_index = num_bins - 1

        bins[bin_index] += 1

    # Expected frequency for uniform distribution
    expected_freq = len(data) / num_bins
    expected = [expected_freq] * num_bins

    # Perform chi-squared test
    chi2_stat, p_value = chisquare(bins, expected)

    return chi2_stat, p_value, bins


def visualize_results(data, bins_count, chi2_stat, p_value):

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    fig.suptitle(
        "Random Number Uniformity Test (Chi-Squared Method)",
        fontsize=16
    )

    # Histogram
    axes[0].hist(
        data,
        bins=bins_count,
        edgecolor='black',
        alpha=0.7,
        color='skyblue'
    )

    axes[0].set_xlabel('Random Number Value')
    axes[0].set_ylabel('Frequency')
    axes[0].set_title('Distribution of Random Numbers')

    axes[0].grid(axis='y', alpha=0.3)

    # Chi-squared test results
    axes[1].axis('off')

    results_text = f"""
Chi-Squared Test Results
________________________

Number of samples: {len(data)}
Number of bins: {bins_count}

Chi-squared statistic: {chi2_stat:.4f}
P-value: {p_value:.4f}

Significance level: 0.05

Result:
{'PASS - Data is uniform' if p_value > 0.05 else 'FAIL - Data is not uniform'}

Interpretation:
If p-value > 0.05:
Random numbers follow uniform distribution.

If p-value <= 0.05:
Random numbers do not follow uniform distribution.
"""

    axes[1].text(
        0.1,
        0.5,
        results_text,
        fontsize=11,
        family='monospace',
        verticalalignment='center',
        bbox=dict(
            boxstyle='round',
            facecolor='wheat',
            alpha=0.5
        )
    )

    plt.tight_layout()
    plt.show()


def main():

    num_samples = 1000
    num_bins = 10

    random_numbers = generate_random_numbers(
        num_samples,
        seed=42
    )

    chi2_stat, p_value, bins = chi_squared_test(
        random_numbers,
        num_bins
    )

    visualize_results(
        random_numbers,
        num_bins,
        chi2_stat,
        p_value
    )


if __name__ == "__main__":
    main()