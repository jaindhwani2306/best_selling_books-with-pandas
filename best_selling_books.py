import pandas as pd
import matplotlib.pyplot as plt
df= pd.read_csv('bestsellers with categories.csv')

print(df.head())
print(df.shape)
print(df.columns)
print(df.describe())

df.drop_duplicates(inplace=True)
df.rename(columns={"Name": "Title", "Year": "Publication Year", "User Rating": "Rating"}, inplace=True)
df["Price"] = df["Price"].astype(float)


#analyzing author popularity
author_counts = df['Author'].value_counts()
print(author_counts)

#analyzing average rating by genre
avg_rating_by_genre = df.groupby("Genre")["Rating"].mean()
print(avg_rating_by_genre)

# Export top selling authors to a CSV file
author_counts.head(10).to_csv("top_authors.csv")

# Export average rating by genre to a CSV file
avg_rating_by_genre.to_csv("avg_rating_by_genre.csv")
#yearly trends
yearly_trends = df.groupby("Publication Year").agg({"Title": "count", "Rating": "mean"})
print(yearly_trends)
import matplotlib.pyplot as plt


top_10_authors = author_counts.head(10)

# Plot bar chart
plt.figure(figsize=(10,6))
top_10_authors.plot(kind="bar", color="skyblue", edgecolor="black")

plt.title("Top 10 Authors by Number of Bestsellers", fontsize=14)
plt.xlabel("Author", fontsize=12)
plt.ylabel("Number of Bestsellers", fontsize=12)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()





