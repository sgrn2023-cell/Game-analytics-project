import pandas as pd
from database import get_db_connection

# COMPETITIONS QUERY

#List all competitions
def competitions_per_category():

    connection, cursor = get_db_connection()
    query = """
    SELECT comp.competition_name, cat.category_name 
    FROM tennis.competitions comp 
    INNER JOIN tennis.categories cat
     ON comp.category_id = cat.category_id
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

#Count the number of competitions 
def number_competitions ():

    connection, cursor = get_db_connection()
    query = """
    SELECT cat.category_name,
           COUNT(comp.competition_id) AS competition_count
    FROM categories cat
    LEFT JOIN competitions comp
    ON cat.category_id = comp.category_id
    GROUP BY cat.category_name
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

# competitions of type 'doubles'
def competitions_type():
    connection, cursor = get_db_connection()
    query = """
    SELECT * FROM tennis.competitions WHERE type = 'doubles'
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

#Identify parent competitions 
def parent_competitions():
    connection, cursor = get_db_connection()
    query = """
    SELECT parent.competition_id AS parent_id, parent.competition_name AS parent_name, child.competition_id AS sub_id, child.competition_name AS sub_name 
    FROM Tennis.Competitions child 
    JOIN Tennis.Competitions parent  ON child.parent_id = parent.competition_id
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

#distribution of competition types by category
def types_by_category():
    connection, cursor = get_db_connection()
    query = """
    SELECT cat.category_name, comp.Type AS competition_type, COUNT(*) AS competition_count
    FROM Tennis.Competitions comp 
    JOIN Tennis.Categories cat ON comp.category_id = cat.category_id 
    GROUP BY cat.category_name, comp.Type 
    ORDER BY cat.category_name, competition_count DESC
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

#List all competitions with no parent
def competitions_no_parent():
    connection, cursor = get_db_connection()
    query = """
    SELECT competition_id, competition_name
      FROM tennis.competitions WHERE parent_id IS NULL
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

#Venues  Query

#venues along with complex name
def venues_complex_name():
    connection, cursor = get_db_connection()
    query = """
   SELECT v.venue_id, v.venue_name, v.city_name, v.country_name, v.country_code, v.timezone, c. complexes_name 
   FROM tennis.venues v 
   JOIN tennis.complexes c ON v.complexes_id = c.complexes_id
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

#Count the number of venues in each complex
def number_of_venues():
    connection, cursor = get_db_connection()
    query = """
   SELECT c.complexes_name, COUNT(v.venue_id) AS venue_count 
   FROM tennis.complexes c
    LEFT JOIN tennis.venues v ON c.complexes_id = v.complexes_id 
    GROUP BY c.complexes_name
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

#Identify all venues and their timezones
def venues_timezones():
    connection, cursor = get_db_connection()
    query = """
   SELECT venue_id, venue_name, timezone FROM tennis.venues
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

# venues grouped by country
def venues_grouped():
    connection, cursor = get_db_connection()
    query = """
  SELECT country_name, COUNT(venue_name) AS venue_count 
  FROM tennis.venues GROUP BY country_name ORDER BY country_name
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

#all venues for a specific complex
def venues_complex():
    connection, cursor = get_db_connection()
    query = """
  SELECT c.complexes_name, v.venue_id, v.venue_name
  FROM tennis.venues v JOIN tennis.complexes c ON v.complexes_id = c.complexes_id 
  ORDER BY c.complexes_name 
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

#Competitors and ranking Query

#all competitors with their rank and points
def competitors_with_rank():
    connection, cursor = get_db_connection()
    query = """
  SELECT c.competitor_id, c.name, r.rank_name, r.points 
  FROM tennis.competitors c LEFT JOIN tennis.ranking r ON c.competitor_id = r.competitor_id
  ORDER BY r.rank_name
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

# TOP 5 COMPETITORS
def top_5_competitors():
    connection, cursor = get_db_connection()
    query = """
    SELECT c.competitor_id, c.name, r.rank_name, r.points
    FROM competitors c
    JOIN ranking r
    ON c.competitor_id = r.competitor_id
    WHERE r.rank_name BETWEEN 1 AND 5
    ORDER BY r.rank_name ASC
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

#competitors with no rank movement
def no_rank_movement():
    connection, cursor = get_db_connection()
    query = """
    SELECT c.competitor_id,c.name, r.rank_name, r.points 
    FROM tennis.competitors c 
    LEFT JOIN tennis.ranking r ON c.competitor_id=r.competitor_id 
    WHERE r.movement=0 ORDER BY r.rank_name
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

#Count the number of competitors per country
def country_distribution():
    connection, cursor = get_db_connection()
    query = """
    SELECT c.country, COUNT(*) AS competitor_count 
    FROM tennis.competitors AS c GROUP BY  c.country 
    ORDER BY competitor_count DESC
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df

#competitors with the highest points in the current week
def highest_points():
    connection, cursor = get_db_connection()
    query = """
    SELECT c.competitor_id, c.name, r.rank_name, r.points AS max_points_scored 
    FROM tennis.competitors c JOIN tennis.ranking r ON c.competitor_id = r.competitor_id 
    WHERE r.points = (SELECT MAX(points) FROM tennis.ranking)
    """
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    connection.close()
    return df