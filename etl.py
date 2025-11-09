#import necessary libraries
import numpy as np
import pandas as pd
import sqlite3
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed


#Data Modeling (Database creation)
conn = sqlite3.connect("movies_database.db")
with open("schema.sql",'r') as schema_file:
    conn.executescript(schema_file.read())

#ETL pipeline

#Data Extraction
movies = pd.read_csv("datasets/movies.csv")
ratings = pd.read_csv("datasets/ratings.csv")
movies = pd.merge(movies,ratings,on="movieId",how='inner')

#fetching only random 100 samples due to limited api access
movies = movies.sample(100)        

#resetting the index
movies.reset_index(inplace=True)
movies = movies.drop("index",axis=1)

#Cleaning titles and year columns
titles = [i.rsplit(maxsplit=1)[0].strip() if i.rsplit(maxsplit=1)[-1].strip(')(').isdigit() else i.strip() for i in movies['title']]
year = [int(i.rsplit(maxsplit=1)[-1].strip(')(')) if i.rsplit(maxsplit=1)[-1].strip(')(').isdigit() else np.nan for i in movies['title']]
movies['title']=titles
movies['year']=year


API_KEY = "916013d1"

def process_movie(title, year):
    URL = f"http://www.omdbapi.com/?apikey={API_KEY}&t={title}&y={year}"
    response = requests.get(URL)
    data = response.json()

  
    if data.get("Response") == "False":
        URL = f"http://www.omdbapi.com/?apikey={API_KEY}&t={title}"
        response = requests.get(URL) 
        data = response.json()

    if data.get("Response") == "True":
        movie_data = {
            "title": title,
            "year": year,
            "Type": data.get("Type", "N/A"),
            "Director": data.get("Director", "N/A"),
            "Writer": data.get("Writer", "N/A"),
            "Actors": data.get("Actors", "N/A"),
            "Language": data.get("Language", "N/A"),
            "Country": data.get("Country", "N/A"),
            "BoxOffice": data.get("BoxOffice", "N/A"),
        }
    else:
        movie_data = {"title": title, "error": "No data found"}

    return movie_data

def api_data():
    results = []
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(process_movie, title, year) for title, year in zip(movies["title"], movies["year"])]
        for f in as_completed(futures):
            results.append(f.result())
    return results


result = api_data()

#Merging the data 
movies1 = pd.DataFrame(result)
df = pd.merge(movies,movies1,on="title")

#Handling Missing values
df = df.drop(columns=['error','year_y','timestamp'], errors='ignore')
df.dropna(inplace=True)

#Handling genre column
movie_genres = (
    movies[['movieId', 'genres']]
    .assign(genre=movies['genres'].str.split('|'))
    .explode('genre')
    .drop(columns='genres')
)

#renaming the column
df.rename(columns={"year_x":"year"},inplace=True)

#Handling Boxoffice column
if "BoxOffice" in df.columns:
    df["BoxOffice"] = df["BoxOffice"].astype(str)
    df["BoxOffice"] = df["BoxOffice"].str.replace(",", "")
    df["BoxOffice"] = df["BoxOffice"].str.replace("N/A", "0")
    df["BoxOffice"] = df["BoxOffice"].str.strip("$")
    df["BoxOffice"] = pd.to_numeric(df["BoxOffice"], errors="coerce").fillna(0).astype(int)
    
    avg = round(df["BoxOffice"].mean())
    df.loc[df["BoxOffice"] == 0, "BoxOffice"] = avg
else:
    print("'BoxOffice' column not found — skipping BoxOffice cleaning.")


#saving the cleaned data
df.to_csv("cleaned_df.csv")
# Ensure missing columns exist
for col in ['Director', 'Writer', 'Actors', 'Language', 'Country', 'BoxOffice']:
    if col not in df.columns:
        df[col] = None

#Insert data
df[['movieId', 'title','year','Director','Writer','Actors','Language','Country','BoxOffice']].to_sql('movies', conn, if_exists='replace', index=False)
df[['userId','movieId','rating']].to_sql('ratings', conn, if_exists='replace', index=False)
movie_genres.to_sql('movie_genres', conn, if_exists='replace', index=False)



#Answers for the sql queries
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("movies_database.db")

# Read and execute SQL file
with open("queries.sql", "r") as file:
    sql_script = file.read()

# Split queries by semicolon (if multiple in one file)
queries = [q.strip() for q in sql_script.split(';') if q.strip()]

for i, query in enumerate(queries, 1):
    print(f"\n--- Query {i} Result ---")
    try:
        df = pd.read_sql_query(query, conn)
        print(df)
    except Exception as e:
        print("Error in query:", e)

conn.close()
