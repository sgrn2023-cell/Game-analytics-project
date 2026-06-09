# 🎾 Tennis Competitor Analytics Dashboard

## 📌 Project Overview

The Tennis Competitor Analytics Dashboard is an end-to-end sports analytics project developed using the Sportradar Tennis API. The project focuses on extracting tennis competition data, transforming nested JSON structures into relational tables, storing them in SQL databases, and building an interactive analytics dashboard using Streamlit.

The application enables users to explore competitions, venues, complexes, rankings, and competitor insights through SQL queries, visualizations, and interactive filters.


# 🎯 Problem Statement

The goal of this project is to build a comprehensive sports analytics solution that:

* Extracts tennis competition data from Sportradar API
* Converts nested JSON into structured relational schema
* Stores processed data into MySQL and SQLite databases
* Performs SQL-based analytics
* Builds an interactive Streamlit dashboard for data exploration and visualization


# 🚀 Features

##  Competition Analytics

* List all competitions with category names
* Analyze competition types (Singles, Doubles, Mixed)
* Parent-child competition hierarchy analysis
* Category-wise competition distribution

##  Venue & Complex Analysis

* Venue details by country
* Complex-wise venue count
* Venue timezone analysis
* Country-wise venue distribution

##  Competitor Rankings

* Top-ranked competitors
* Competitor points analysis
* Country-wise competitor distribution
* Stable rank movement analysis

##  Interactive Dashboard

* Sidebar filters
* Dynamic SQL queries
* Interactive tables
* Plotly visualizations
* Responsive Streamlit interface


#  Technologies Used

 Technology      Purpose                     

 Python          Data Extraction & Processing 
 Requests        API Integration              
 Pandas          Data Transformation          
 MySQL           Database Storage             
 SQLite          Streamlit Integration        
 Streamlit       Dashboard Development        
 Plotly          Interactive Visualizations   
 Sportradar API  Tennis Data Source           


# 🏗️ Architecture Flow

Sportradar API
       ↓
Python Requests
       ↓
JSON Parsing
       ↓
Pandas DataFrames
       ↓
MySQL Database
       ↓
SQL Queries
       ↓
SQLite Integration
       ↓
Streamlit Dashboard
       ↓
Interactive Analytics

# 📡 API Endpoints Used

## 1. Competitions API

https://api.sportradar.com/tennis/trial/v3/en/competitions.json

## 2. Complexes API

https://api.sportradar.com/tennis/trial/v3/en/complexes.json

## 3. Doubles Competitor Rankings API

https://api.sportradar.com/tennis/trial/v3/en/double_competitors_rankings.json

# 🔄 ETL Pipeline

## Extract

* Retrieved tennis competition data from Sportradar API
* Fetched competitions, rankings, venues, and complexes

## Transform

* Parsed nested JSON responses
* Converted hierarchical JSON into relational tables
* Removed duplicates and handled NULL values

## Load

* Loaded cleaned data into MySQL database
* Integrated SQLite database for Streamlit dashboard

# 🗄️ Database Schema

## Tables Used

### Categories

* category_id (Primary Key)
* category_name

### Competitions

* competition_id (Primary Key)
* competition_name
* type
* gender
* parent_id
* category_id (Foreign Key)

### Complexes

* complexes_id (Primary Key)
* complexes_name

### Venues

* venue_id (Primary Key)
* venue_name
* city_name
* country_name
* timezone
* complexes_id (Foreign Key)

### Competitors

* competitor_id (Primary Key)
* name
* country
* country_code
* abbreviation

### Ranking

* rank_id (Primary Key)
* rank_name
* movement
* points
* competitions_played
* competitor_id (Foreign Key)


# 📊 SQL Queries Implemented

## Competition Queries

* Competitions with category names
* Competition count by category
* Doubles competitions analysis
* Parent-child competition hierarchy
* Competition distribution by type

## Venue Queries

* Venue and complex relationships
* Country-wise venue analysis
* Complexes with multiple venues
* Venue timezone analysis

## Competitor Queries

* Top 5 competitors
* Highest points scored
* Stable rank movements
* Competitor count per country
* Country-wise points analysis


# 📈 Visualizations Added

* Competitors per country (Bar Chart)
* Competition type distribution (Pie Chart)
* Top 10 competitors by points
* Venue distribution analysis

# 🖥️ Streamlit Dashboard Modules

## 🏟 Competitions Dashboard

* Competition insights
* Category filtering
* Competition hierarchy analysis

## 📍 Venues & Complexes Dashboard

* Venue exploration
* Country-based filtering
* Complex analysis

## 🎾 Competitor Rankings Dashboard

* Rankings analysis
* Top competitors
* Country-wise competitor insights

## 📊 Analytical Insights Dashboard

* Advanced SQL analysis
* Aggregated insights
* Interactive visual analytics


#  Error Handling Implemented

* API request exception handling
* SQL connection error handling
* Empty API response validation
* Safe SQL query execution
* Streamlit empty dataframe handling

Example:
try:
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()

    else:
        print("API Error")

except requests.exceptions.RequestException as e:
    print(e)

# ⚡ Performance Optimization

* Removed duplicate records using Pandas
* Used normalized database schema
* Implemented SQL joins efficiently
* Added modular query execution
* Optimized dashboard loading

# 📂 Project Structure

Tennis_Analytics_Project/

 Sport_radar_API_1_sqlite3
 api_extract.py
 database.py
 queries.py
 requirements.txt
 README.md
 tennis.db

# ▶️ How to Run the Project

## 1. Clone the Repository

git clone <your-github-repo-link>

## 2. Install Required Libraries

pip install streamlit pandas requests pillow plotly mysql-connector-python

## 3. Run Streamlit Application

Sport_radar_API_1_sqlite3.py

# 📦 Requirements

streamlit
pandas
plotly
requests
mysql-connector-python
sqlite3

# 📚 Key Learnings

* API integration using Python
* ETL pipeline implementation
* SQL database normalization
* Advanced SQL query writing
* Interactive dashboard development
* Error handling and debugging

# 🔮 Future Enhancements

* Real-time live score tracking
* Machine learning prediction models
* Player performance forecasting
* Cloud deployment
* Authentication system
* Advanced analytics and KPI dashboards

# ✅ Project Outcome

Successfully developed an end-to-end Tennis Competitor Analytics Dashboard capable of:

* Extracting real-time sports data
* Transforming nested JSON structures
* Managing relational databases
* Performing advanced SQL analytics
* Delivering interactive dashboards and insights

# 👨‍💻 Author

Developed using Python, SQL, Streamlit, and Sportradar API for sports analytics and visualization.
