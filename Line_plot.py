import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 8, 4, 10, 7]

plt.plot(x, y, 
         color='purple', 
         marker='o',          # Circle markers
         linestyle='--',      # Dashed line
         linewidth=2, 
         markersize=8, 
         label='Growth Rate')

plt.title("Trend Over Time")
plt.xlabel("Time (s)")
plt.ylabel("Intensity")
plt.legend()
plt.grid(True)
plt.show()
