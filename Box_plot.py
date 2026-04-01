import matplotlib.pyplot as plt

data = [12, 15, 14, 16, 18, 22, 24, 35, 5, 17] # 35 is an outlier

plt.boxplot(data, 
            vert=True,        # Vertical orientation
            patch_artist=True, # Fill with color
            notch=True,       # Narrowing around the median
            boxprops=dict(facecolor='lightblue', color='blue'),
            whiskerprops=dict(color='red', linewidth=1.5),
            flierprops=dict(markerfacecolor='green', marker='D')) # Outlier style

plt.title("Statistical Distribution (Box Plot)")
plt.ylabel("Range")
plt.show()
