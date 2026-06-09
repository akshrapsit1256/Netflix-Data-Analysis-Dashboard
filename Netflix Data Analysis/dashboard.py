import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Netflix Data Analysis Dashboard")

df = pd.read_csv("netflix_titles.csv")

st.subheader("Dataset Preview")
st.write(df.head())

st.subheader("Content Type Distribution")
type_counts = df['type'].value_counts()

fig, ax = plt.subplots()
type_counts.plot(kind='bar', ax=ax)
ax.set_xlabel("Type")
ax.set_ylabel("Count")
ax.set_title("Movies vs TV Shows")
st.pyplot(fig)

st.subheader("Top 10 Countries")
df_country = df.dropna(subset=['country'])
countries = df_country['country'].str.split(',').explode().str.strip()
top_countries = countries.value_counts().head(10)

fig, ax = plt.subplots()
top_countries.plot(kind='bar', ax=ax)
ax.set_xlabel("Country")
ax.set_ylabel("Number of Titles")
ax.set_title("Top 10 Countries Producing Netflix Content")
st.pyplot(fig)

st.subheader("Top 10 Genres")
genres = df['listed_in'].str.split(',').explode().str.strip()
top_genres = genres.value_counts().head(10)

fig, ax = plt.subplots()
top_genres.plot(kind='bar', ax=ax)
ax.set_xlabel("Genre")
ax.set_ylabel("Count")
ax.set_title("Top 10 Genres in Netflix Content")
st.pyplot(fig)

st.subheader("Release Year Trend")
year_counts = df['release_year'].value_counts().sort_index()

fig, ax = plt.subplots()
year_counts.plot(kind='line', ax=ax)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Titles")
ax.set_title("Netflix Content Growth Over Years")
st.pyplot(fig)

st.subheader("Ratings Distribution")
ratings = df['rating'].value_counts()

fig, ax = plt.subplots()
ratings.plot(kind='bar', ax=ax)
ax.set_xlabel("Rating")
ax.set_ylabel("Count")
ax.set_title("Netflix Ratings Distribution")
st.pyplot(fig)

st.subheader("Movie Duration Distribution")
movies = df[df['type'] == "Movie"]
movie_duration = movies['duration'].str.replace(' min', '').astype(float)

fig, ax = plt.subplots()
ax.hist(movie_duration, bins=30)
ax.set_xlabel("Duration (Minutes)")
ax.set_ylabel("Number of Movies")
ax.set_title("Movie Duration Distribution")
st.pyplot(fig)

st.subheader("TV Show Duration Distribution")
tv = df[df['type'] == "TV Show"]
tv_duration = tv['duration'].str.replace(' Seasons', '').str.replace(' Season', '').astype(float)

fig, ax = plt.subplots()
ax.hist(tv_duration, bins=30)
ax.set_xlabel("Seasons")
ax.set_ylabel("Number of TV Shows")
ax.set_title("TV Show Duration Distribution")
st.pyplot(fig)

st.subheader("Insights")
st.write("""
- Netflix has more Movies than TV Shows
- USA and India are top content producers
- Drama is the most common genre
- Netflix expanded significantly after 2015
- Most movies are 80-120 minutes long
- Most TV shows have 1-2 seasons
""")