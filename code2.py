import matplotlib.pyplot as plt
import numpy as np

# 1. Read from CSV-file (skipping header if it exists)
# Adjust delimiter if your CSV uses semicolons ';' instead of commas ','
data = np.genfromtxt('weight-height.csv', delimiter=',', skip_header=1)

# 2. Collect lengths (assuming column 1) and weights (assuming column 2)
# Check your CSV layout; adjust index 1 and 2 if needed (e.g., 0 and 1)
length_inches = data[:, 1]
weight_pounds = data[:, 2]

# 3. Convert units
# 1 inch = 2.54 cm, 1 pound = 0.45359237 kg
length_cm = length_inches * 2.54
weight_kg = weight_pounds * 0.45359237

# 4. Calculate means
mean_length = np.mean(length_cm)
mean_weight = np.mean(weight_kg)

print(f"Mean Length: {mean_length:.2f} cm")
print(f"Mean Weight: {mean_weight:.2f} kg")

# 5. Draw a histogram of the lengths
plt.figure(figsize=(8, 6))
plt.hist(length_cm, bins=20, color='skyblue', edgecolor='black', alpha=0.7)
plt.xlabel('Length (cm)')
plt.ylabel('Frequency')
plt.title('Histogram of Student Lengths')
plt.grid(True, linestyle='--', alpha=0.5)

# Show the plot
plt.show()