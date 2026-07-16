import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("books.csv")

# Count books by rating
rating_count = df["Rating"].value_counts()

# Create bar chart
plt.figure(figsize=(8,5))
rating_count.plot(kind="bar", color="skyblue", edgecolor="black")

plt.title("Number of Books by Rating")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

# Save chart
plt.savefig("output/rating_bar_chart.png")

# Show chart
plt.show()

print("Bar chart saved successfully!")


# Histogram - Price Distribution

plt.figure(figsize=(8,5))

plt.hist(df["Price"], bins=15, color="lightgreen", edgecolor="black")

plt.title("Distribution of Book Prices")
plt.xlabel("Price")
plt.ylabel("Number of Books")

# Save chart
plt.savefig("output/price_histogram.png")

# Display chart
plt.show()

print("Histogram saved successfully!")
 


# Pie Chart - Rating Distribution


plt.figure(figsize=(7,7))

rating_count = df["Rating"].value_counts()

plt.pie(
    rating_count,
    labels=rating_count.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Book Rating Distribution")

# Save chart
plt.savefig("output/rating_pie_chart.png")

# Display chart
plt.show()

print("Pie chart saved successfully!")


# Box Plot - Price Distribution


plt.figure(figsize=(8,5))

plt.boxplot(df["Price"])

plt.title("Box Plot of Book Prices")
plt.ylabel("Price")

# Save chart
plt.savefig("output/price_boxplot.png")

# Display chart
plt.show()

print("Box plot saved successfully!")
