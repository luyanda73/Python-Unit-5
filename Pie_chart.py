import matplotlib.pyplot as plt

sizes = [30, 20, 25, 25]
labels = ['Java', 'Python', 'C++', 'Ruby']
explode = (0.1, 0, 0, 0)  # "Explode" the 1st slice

plt.pie(sizes, 
        labels=labels, 
        autopct='%1.1f%%',   # Format the percentage
        startangle=140,      # Rotate starting point
        shadow=True, 
        explode=explode, 
        colors=['cyan', 'orange', 'green', 'pink'],
        wedgeprops={'edgecolor': 'black'})

plt.title("Language Popularity")
plt.show()
