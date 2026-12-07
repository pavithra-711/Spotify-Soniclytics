import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Spotify dataset
df = pd.read_csv("soniclytics_spotify_sample.csv")

# Display first 5 records
print("SPOTIFY DATASET")
print(df.head())

# Dataset information
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
df.info()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# STEP 2: DATA CLEANING

print("\n--- DATA CLEANING ---")

# Check duplicate records
print("Duplicate Records:", df.duplicated().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Convert duration from milliseconds to minutes
df["Duration_Minutes"] = df["Duration_ms"] / 60000

# Round duration to 2 decimal places
df["Duration_Minutes"] = df["Duration_Minutes"].round(2)

# Check cleaned dataset
print("\nCleaned Dataset:")
print(df.head())

print("\nFinal Dataset Shape:")
print(df.shape)

# Save cleaned dataset
df.to_csv("cleaned_spotify_data.csv", index=False)

print("\nCleaned dataset saved successfully!")

# STEP 3: MATPLOTLIB VISUALIZATION

# Find top 10 artists based on popularity
top_artists = df.groupby("Artist")["Popularity"].mean()
top_artists = top_artists.sort_values(ascending=False).head(10)

# Create bar chart
plt.figure(figsize=(10, 5))

plt.bar(
    top_artists.index,
    top_artists.values,
    color="skyblue",
    edgecolor="black"
)

plt.title("Top 10 Popular Artists", fontsize=16)
plt.xlabel("Artists")
plt.ylabel("Average Popularity")
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

# mysql connector
# MYSQL CONNECTION

from sqlalchemy import create_engine
from sqlalchemy.engine import URL

connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="pavi@123",
    host="localhost",
    database="soniclytics"
)

engine = create_engine(connection_url)

df.to_sql(
    name="songs",
    con=engine,
    if_exists="append",
    index=False
)

print("Data successfully inserted into MySQL!")