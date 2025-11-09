# MOVIE DATA PIPELINE

This project is created as part of my Data Engineering assignment.
The main goal is to build a simple ETL pipeline that can take data from different sources, clean it, and load it into a database for analysis.


# Project Overview

The project reads movie data from the *MovieLens dataset* (movies.csv and ratings.csv) and then fetches extra details like Director, Language, and Box Office from the *OMDb API*.
After cleaning and transforming the data, it stores everything inside a *SQLite database* and runs a few SQL queries to get some insights.


# Steps to Run

1. Open the project folder in VS Code or Command Prompt.

2. Create a virtual environment and activate it:
   python -m venv myenv
   myenv\Scripts\activate

3. Install the required libraries:
   pip install -r requirements.txt

4. Make sure `movies.csv` and `ratings.csv` are inside the *datasets* folder.

5. Run the ETL file:
   python etl.py

6. Once it completes, you’ll see a file called *movies_database.db* created.
   You can open it in *DB Browser for SQLite* to check the tables and results.


# What This Project Does

- Reads movie and rating data from CSV files
- Fetches movie details from the OMDb API using an API key
- Cleans missing values and converts data types
- Splits genres into a separate table for easy analysis
- Loads all data into an SQLite database
- Runs SQL queries to answer:

   Highest rated movie
   Top 5 genres with best average rating
   Director with most movies
   Average rating of movies by year

# Technologies Used

*Python*
*Pandas*
*Requests*
*SQLite*

# Learnings

While doing this project, I learned how to:

- Connect APIs with Python
- Clean and transform data using pandas
- Design a small database schema
- Write and run SQL queries
- Handle missing or mismatched data


# Author
*Manasa B M*
[GitHub Profile](https://github.com/Manasa-B-M)
Bangalore, Karnataka

That’s all about this project.
It helped me understand how data flows through a complete ETL pipeline — from extraction to final analysis.
