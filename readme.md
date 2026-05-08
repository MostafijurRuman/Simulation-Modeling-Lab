````md id="x9m4pq"
# Random Number Generation and Uniformity Testing Programs

This repository contains 4 Python programs related to random number generation, probability distributions, and uniformity testing.

---

# Project Files

```bash
1. random_histogram.py
2. exponential_distribution.py
3. linear_congruential_method.py
4. chi_squared_uniformity_test.py
```

---

# Programs Overview

## 1. Random Number Generation and Histogram

### File

```bash
random_histogram.py
```

### Description

- Generates random numbers between a user-defined range
- Displays generated numbers
- Plots histogram of random numbers

### Required Packages

```bash
pip install matplotlib
```

### Run Command

```bash
python random_histogram.py
```

---

## 2. Exponential Distribution using Inverse Transformation Method

### File

```bash
exponential_distribution.py
```

### Description

- Generates 10000 exponentially distributed random numbers
- Uses inverse transformation method
- Fits exponential distribution curve
- Displays histogram and theoretical distribution

### Formula

\[
X = -\frac{\ln(U)}{\lambda}
\]

### Required Packages

```bash
pip install numpy scipy matplotlib
```

### Run Command

```bash
python exponential_distribution.py
```

---

## 3. Linear Congruential Method and Uniformity Test

### File

```bash
linear_congruential_method.py
```

### Description

- Generates pseudorandom numbers using Linear Congruential Generator (LCG)
- Performs Kolmogorov-Smirnov (KS) uniformity test
- Displays histogram and scatter plot

### Formula

\[
X_{n+1} = (aX_n + c) \bmod m
\]

### Required Packages

```bash
pip install scipy matplotlib
```

### Run Command

```bash
python linear_congruential_method.py
```

---

## 4. Chi-Squared Uniformity Test

### File

```bash
chi_squared_uniformity_test.py
```

### Description

- Generates random numbers using Python random module
- Tests uniformity using Chi-Squared Test
- Displays histogram and test results

### Formula

\[
\chi^2 = \sum \frac{(O_i - E_i)^2}{E_i}
\]

### Required Packages

```bash
pip install scipy matplotlib
```

### Run Command

```bash
python chi_squared_uniformity_test.py
```

---

# How to Run the Programs

## Step 1: Install Python

Download and install Python:

https://www.python.org/downloads/

---

## Step 2: Install VS Code

Download VS Code:

https://code.visualstudio.com/

---

## Step 3: Install Required Packages

Open terminal in VS Code and run:

```bash
pip install numpy scipy matplotlib
```

---

## Step 4: Run Any Program

Example:

```bash
python random_histogram.py
```

or

```bash
python exponential_distribution.py
```

---

# Technologies Used

- Python
- NumPy
- SciPy
- Matplotlib

---

# Expected Output

The programs will generate:

- Random numbers
- Histograms
- Distribution fitting graphs
- Uniformity test results
- Scatter plots

---

# Author

Mostafijur Ruman
````
