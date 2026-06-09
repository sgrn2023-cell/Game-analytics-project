import mysql.connector

def get_db_connection():
    connection= mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sangeetha"
        database="tennis"
        )
    return connection, connection.cursor()

# CREATE DATABASE & TABLES
def create_tables():

    connection = mysql.connector.connect(
        host="localhost",
        user="root"
    )

    cursor = connection.cursor()

    cursor.execute("CREATE DATABASE IF NOT EXISTS tennis")

    cursor.execute("USE tennis")

    # Categories Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        category_id VARCHAR(50) PRIMARY KEY,
        category_name VARCHAR(100)
    )
    """)
    # Competitions Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS competitions (
        competition_id VARCHAR(50) PRIMARY KEY,
        competition_name VARCHAR(100),
        type VARCHAR(50),
        parent_id VARCHAR(50),
        gender VARCHAR(20),
        category_id VARCHAR(50),
        FOREIGN KEY (category_id)
        REFERENCES categories(category_id)
    )
    """)
    # Complexes Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS complexes (
        complexes_id VARCHAR(50) PRIMARY KEY,
        complexes_name VARCHAR(100)
    )
    """)
    # Venues Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS venues (
        venue_id VARCHAR(50) PRIMARY KEY,
        venue_name VARCHAR(100),
        city_name VARCHAR(100),
        country_name VARCHAR(100),
        country_code VARCHAR(10),
        timezone VARCHAR(100),
        complexes_id VARCHAR(50),
        FOREIGN KEY (complexes_id)
        REFERENCES complexes(complexes_id)
    )
    """)
    # Competitors Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS competitors (
        competitor_id VARCHAR(50) PRIMARY KEY,
        name VARCHAR(100),
        country VARCHAR(100),
        country_code VARCHAR(10),
        abbreviation VARCHAR(20)
    )
    """)
    # Ranking Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ranking (
        rank_id INT AUTO_INCREMENT PRIMARY KEY,
        rank_name INT,
        movement INT,
        points INT,
        competitions_played INT,
        competitor_id VARCHAR(50),
        FOREIGN KEY (competitor_id)
        REFERENCES competitors(competitor_id)
    )
    """)
    connection.commit()

    cursor.close()
    connection.close()

# INSERT DATA FUNCTIONS
def insert_dataframe(df, query):
    connection, cursor = get_db_connection()
    data = df.values.tolist()
    cursor.executemany(query, data)
    
    connection.commit()
    cursor.close()
    connection.close()