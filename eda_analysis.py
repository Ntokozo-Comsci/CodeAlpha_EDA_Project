import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("../datasets/netflix_titles.csv")

# Show first 5 rows
print("\nFIRST 5 ROWS")
print(df.head())

# Dataset information
print("\nDATASET INFO")
print(df.info())

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Count Movies vs TV Shows
print("\nCONTENT TYPES")
print(df['type'].value_counts())

# Top countries
print("\nTOP COUNTRIES")
print(df['country'].value_counts().head(10))

# Graph: Movies vs TV Shows
sns.countplot(x='type', data=df)

plt.title("Movies vs TV Shows on Netflix")

plt.savefig("charts/movies_vs_tvshows.png")

print("Graph saved successfully!")

# Top 10 countries graph

plt.figure(figsize=(12,6))

top_countries = df['country'].value_counts().head(10)

top_countries.plot(kind='bar')

plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Country")
plt.ylabel("Number of Titles")

plt.savefig("charts/top_countries.png")

print("Second graph saved successfully!")


# Release year distribution

plt.figure(figsize=(12,6))

df['release_year'].hist(bins=30)

plt.title("Distribution of Netflix Release Years")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.savefig("charts/release_year_distribution.png")

print("Release year graph saved successfully!")

# Ratings analysis

plt.figure(figsize=(12,6))

df['rating'].value_counts().plot(kind='bar')

plt.title("Netflix Content Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")

plt.savefig("charts/content_ratings.png")

print("Ratings graph saved successfully!")

# Missing values heatmap

plt.figure(figsize=(10,6))

sns.heatmap(df.isnull(), cbar=False)

plt.title("Missing Values Heatmap")

plt.savefig("charts/missing_values_heatmap.png")

print("Missing values heatmap saved successfully!")# Missing values heatmap

plt.figure(figsize=(10,6))

sns.heatmap(df.isnull(), cbar=False)

plt.title("Missing Values Heatmap")

plt.savefig("charts/missing_values_heatmap.png")

print("Missing values heatmap saved successfully!")


