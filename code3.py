import matplotlib.pyplot as plt
import numpy as np

# Create the numpy vectors
x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
y = np.array([-0.57, -2.57, -4.80, -7.36, -8.78, -10.52, -12.85, -14.69, -16.78])

# Draw the scatter plot using '+' symbol
plt.figure(figsize=(8, 6))
plt.scatter(x, y, marker='+', color='blue', s=100, label='Data Points')

# Set labels and title
plt.xlabel('x values')
plt.ylabel('y values')
plt.title('Scatter Pattern of Points (x, y)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

# Show the plot
plt.show()