import matplotlib.pyplot as plt
import numpy as np

# Define x values
x = np.linspace(-5, 5, 100)

# Define the lines
y1 = 2 * x + 1
y2 = 2 * x + 2
y3 = 2 * x + 3

# Plot with different colors, line styles, and markers for distinct B&W visibility
plt.figure(figsize=(8, 6))
plt.plot(x, y1, color='black', linestyle='-', label='$y = 2x + 1$')
plt.plot(x, y2, color='gray', linestyle='--', label='$y = 2x + 2$')
plt.plot(x, y3, color='black', linestyle=':', label='$y = 2x + 3$')

# Add labels, title, and legend
plt.xlabel('Horizontal Axis (x)')
plt.ylabel('Vertical Axis (y)')
plt.title('Plot of Three Linear Equations')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

# Show the plot
plt.show()