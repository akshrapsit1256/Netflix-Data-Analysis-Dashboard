import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data_set = pd.read_csv("netflix_titles.csv")

print(data_set.head())
print(data_set.shape)
print(data_set.info())

print(data_set.isna().sum())

print(data_set['type'].value_counts())

df = data_set.dropna(subset=['country'])

countries = df['country'].str.split(',')

countries = countries.explode()

countries = countries.str.strip()

top_countries = countries.value_counts().head(10)

print(top_countries)

genres=data_set['listed_in'].str.split(',')
genres=genres.explode()
genres=genres.str.strip()
top_genres=genres.value_counts().head(10)
print(top_genres)



top_release_year=data_set['release_year'].value_counts().sort_index()
print(top_release_year)


rating=data_set['rating'].value_counts()
print(rating)



movies=data_set[data_set['type']=="Movie"]
TV_shows=data_set[data_set['type']=="TV Show"]

movie_duration=movies['duration'].str.replace('min', '').astype(float)
print(movie_duration.describe())

tv_duration = TV_shows['duration'].str.replace(' Seasons', '').str.replace(' Season', '').astype(float)
print(tv_duration)


X=['Movie','TV Shows']
Y=[6131,2676]
plt.bar(X,Y)
plt.title("Netflix Count of Movies and TV shows")
plt.xlabel("Type",)
plt.ylabel("Count") 

plt.show()



plt.figure(figsize=(10,5))
top_countries.plot(kind='bar')

plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Country")
plt.ylabel("Number of Titles")  
plt.xticks(rotation=45)
 
plt.show()

plt.figure(figsize=(12,6))
top_genres.plot(kind='bar')

plt.title("Top 10 Genres in Netflix Content")
plt.xlabel("Genre")
plt.ylabel("Count")  
plt.xticks(rotation=45)
 
plt.show()

plt.figure(figsize=(10,5))
top_release_year.plot(kind='line')

plt.title("Netflix growth over time")
plt.xlabel("Year")
plt.ylabel("Count")  
plt.xticks(rotation=45)
 
plt.show()

plt.figure(figsize=(10,5))
rating.plot(kind='bar')

plt.title("Netflix rating")
plt.xlabel("Ratings")
plt.ylabel("Number")  
plt.xticks(rotation=45)
 
plt.show()



plt.figure(figsize=(10,5))
plt.hist(movie_duration, bins=30)

plt.title("Movie Duration Distribution")
plt.xlabel("Minutes")
plt.ylabel("Number of Movies")
plt.show()

plt.figure(figsize=(10,5))
plt.hist(tv_duration, bins=30)

plt.title("TV shows Duration Distribution")
plt.xlabel("Seasons")
plt.ylabel("Number of TV shows")
plt.show()