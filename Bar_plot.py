import matplotlib.pyplot as plt

categories = ['A', 'B', 'C', 'D']
values = [25, 40, 15, 30]

plt.bar(categories, values, 
        color=['skyblue', 'salmon', 'lightgreen', 'gold'], 
        edgecolor='black', 
        linewidth=1.5, 
        width=0.6, 
        alpha=0.8)

plt.title("Sample Bar Plot")
plt.xlabel("Category")
plt.ylabel("Values")
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.show()
