import matplotlib.pyplot as plt

x = [5, 7, 8, 7, 2, 17, 2, 9, 4, 11]
y = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78]

plt.scatter(x, y, 
            c='red',          # Point color
            s=100,            # Size of points
            marker='*',       # Star shape
            alpha=0.6,        # Transparency
            edgecolor='black')

plt.title("Correlation Study")
plt.xlabel("Variable X")
plt.ylabel("Variable Y")
plt.show()
