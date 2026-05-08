import random
import matplotlib.pyplot as plt

# Function to generate n random numbers between given range
def generate_random_numbers(n, lower_bound, upper_bound):
    return [random.uniform(lower_bound, upper_bound) for _ in range(n)]

# Input from user
n = int(input("Enter how many random numbers you want to generate: "))
lower = float(input("Enter the lower bound: "))
upper = float(input("Enter the upper bound: "))

# Generate random numbers
random_list = generate_random_numbers(n, lower, upper)

# Display the numbers
print("\nGenerated Random Numbers:")

for i, number in enumerate(random_list, start=1):
    print(f"{i}: {number}")

# Plotting the histogram
plt.hist(random_list, bins=10, color='skyblue', edgecolor='black')

plt.title("Histogram of Generated Random Numbers")
plt.xlabel("Random Number Range")
plt.ylabel("Frequency")
plt.grid(True)

plt.show()