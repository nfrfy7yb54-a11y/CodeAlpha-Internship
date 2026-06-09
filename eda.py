import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("books.csv")

# Clean price column
df["Price"] = df["Price"].str.replace("Â£", "", regex=False)
df["Price"] = df["Price"].astype(float)

print("Average Price:", df["Price"].mean())
print("Maximum Price:", df["Price"].max())
print("Minimum Price:", df["Price"].min())

plt.hist(df["Price"])
plt.title("Book Price Distribution")
plt.xlabel("Price")
plt.ylabel("Number of Books")

plt.savefig("price_distribution.png")
print("Chart saved successfully!")