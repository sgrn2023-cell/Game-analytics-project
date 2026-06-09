import streamlit as st
import sqlite3
import pandas as pd
from PIL import Image
import plotly.express as px


st.set_page_config(page_title="Tennis Radar Dashboard", layout="wide")
Logo_image = Image.open("C:/Users/Rangarajan/Downloads/Tennis_Logo.jpg")  

st.sidebar.image("C:/Users/Rangarajan/Downloads/sidebar_image_tennis.avif", use_container_width=True)

# Homepage Section
col1, col2 = st.columns([1, 2]) 

with col1:
    st.write("\n")
    st.markdown("### 🎾 Tennis Radar API Overview")
    st.markdown("""Powered by **Tennis Radar**, this dashboard presents real-time data""")
    st.write("Data includes competitions, rankings, venues, players, and more")
    st.write("Perfect for analysts, enthusiasts, and coaches tracking global performance")
    st.write("Updated dynamically based on API endpoints and database sync")

with col2:
    st.image(Logo_image,use_container_width=True)
    st.write("\n")
    st.subheader("***Overview of Rankings, Points, and Global Representation***")
    st.title("Tennis Competitor Dashboard")

    # connection = pymysql.connect(
def get_db_connection():
    connection = sqlite3.connect("tennis.db")
    mycursor = connection.cursor()
    return connection, mycursor

# KPI METRICS
connection, mycursor = get_db_connection()

total_competitions = pd.read_sql("SELECT COUNT(*) as total FROM competitions", connection).iloc[0]["total"]

total_competitors = pd.read_sql("SELECT COUNT(*) as total FROM competitors",connection).iloc[0]["total"]

total_countries = pd.read_sql("SELECT COUNT(DISTINCT country) as total FROM competitors",connection).iloc[0]["total"]

highest_points = pd.read_sql("SELECT MAX(points) as max_points FROM ranking",connection).iloc[0]["max_points"]
  
# DASHBOARD METRICS
st.markdown("## 📌 Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("🏆 Total Competitions", total_competitions)
col2.metric("🎾 Total Competitors", total_competitors)
col3.metric("🌍 Countries", total_countries)
col4.metric("🔥 Highest Points", highest_points)

# Sidebar Navigation
st.sidebar.title("🏆 Tennis Dashboard")
page = st.sidebar.selectbox("Select View", ["🏟 Competitions", "📍 Venues & Complexes", "🎾 Competitor Rankings", "📊 Analysis"])

# PAGE 1: COMPETITIONS
if page == "🏟 Competitions":
    st.title("🏟 Competitions Dashboard")
    st.write("Analyze competitions and categories from Tennis Radar API")

    try:
        connection, mycursor = get_db_connection()
        query = "SELECT * FROM competitions"
        mycursor.execute(query)
        results = mycursor.fetchall()
        columns = [col[0] for col in mycursor.description]
        df = pd.DataFrame(results, columns=columns)
        #st.write(df["type"].unique())   # TEMP CHECK

        st.sidebar.metric("Total Competitions", df["competition_id"].count())

        #comp_type = st.sidebar.selectbox("Filter by Competition Type", ["-- Select --", "singles", "doubles", "mixed_doubles", "mixed"])
        #if comp_type != "-- Select --":
         #   mycursor.execute("SELECT COUNT(*) FROM competitions WHERE type = ?",(comp_type,))
           # #mycursor.execute(query, ('%' + comp_type.lower() + '%',))
           # #filtered_count = mycursor.fetchone()[0]
          #  st.sidebar.metric("Filtered Competitions",mycursor.fetchone()[0])

        comp_type = st.sidebar.selectbox("Filter by Competition Type", ["-- Select --", "singles", "doubles", "mixed_doubles", "mixed"])
        if comp_type != "-- Select --":
            mycursor.execute("SELECT COUNT(*) FROM competitions WHERE LOWER(type) LIKE ?",('%' + comp_type.lower() + '%',))
            #mycursor.execute(query, ('%' + comp_type.lower() + '%',))
            filtered_count = mycursor.fetchone()[0]
            if filtered_count == 0:
                st.sidebar.warning("No matching competitions found.")
            else:
                st.sidebar.metric("Filtered Competitions", filtered_count)

        # Query 1: Competitions with Category Names
        mycursor.execute("""SELECT comp.competition_name, cat.category_name  
                       FROM competitions comp 
                       JOIN categories cat ON comp.category_id = cat.category_id""")
        columns = [col[0] for col in mycursor.description]
        df1 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        # Query 2: Category-wise Competition Count
        mycursor.execute("""SELECT cat.category_name, COUNT(comp.competition_id) AS competition_count 
                       FROM categories cat 
                       LEFT JOIN competitions comp ON cat.category_id = comp.category_id 
                       GROUP BY cat.category_name""")
        columns = [col[0] for col in mycursor.description]
        df2 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Competitions with Categories")
            st.dataframe(df1)
        with col2:
            st.subheader("Competitions per Category")
            st.dataframe(df2)

            fig = px.bar(df2, x="category_name", y="competition_count",title="Competitions by Category", text="competition_count")
            fig.update_layout(xaxis_title="Category", yaxis_title="Competition Count", xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)

        # Query 3: doubles Competitions
        mycursor.execute("""SELECT * FROM competitions WHERE LOWER(type) LIKE '%double%' """)
        columns = [col[0] for col in mycursor.description]
        df3 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        # Query 5:Parent-Child Competitions
        mycursor.execute("""SELECT parent.competition_id AS parent_id, parent.competition_name AS parent_name, child.competition_id AS sub_id, child.competition_name AS sub_name
                 FROM Competitions child JOIN Competitions parent ON child.parent_id = parent.competition_id""")
        columns = [col[0] for col in mycursor.description]
        df5 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        # SIDE BY SIDE LAYOUT
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Doubles Competitions")

            if df3.empty:
                st.warning("No doubles competitions found available in current dataset.")
            else:
                st.dataframe(df3)

        with col2:
            st.subheader("Parent-Child Competitions")

            if df5.empty:
                st.warning("No parent-child competitions found in current dataset.")
            else:
                st.dataframe(df5)
        
        # Query 4: Competitions in 'ITF Men' Category
        connection, mycursor = get_db_connection()
        mycursor.execute("SELECT DISTINCT category_name FROM categories")
        category_list = [row[0] for row in mycursor.fetchall()]

        selected_category = st.selectbox("Select Category", ["-- Select --"] + category_list)
        if selected_category != "-- Select --":
             mycursor.execute("""SELECT comp.competition_id, comp.competition_name FROM competitions comp JOIN categories cat ON comp.category_id = cat.category_id 
                         WHERE cat.category_name = ?""",(selected_category,))
             results = mycursor.fetchall()

             if results:
                df = pd.DataFrame(results, columns=["Competition ID", "Competition Name"])
                st.subheader(f"Competitions in Category: {selected_category}")
                st.dataframe(df)
             else:
                st.warning(f"No competitions found for category: {selected_category}")
        else:
            st.info("Please select a category to view its competitions.") 

        # Query 6: Distribution by Category & Type
        mycursor.execute("""SELECT cat.category_name, comp.Type AS competition_type, COUNT(*) AS competition_count FROM Competitions comp
                    JOIN Categories cat ON comp.category_id = cat.category_id GROUP BY cat.category_name, comp.Type ORDER BY cat.category_name, competition_count DESC""")
        columns = [col[0] for col in mycursor.description]
        df6 = pd.DataFrame(mycursor.fetchall(), columns=columns)
    
        # Query 7:Top-Level Competitions (No Parent)
        mycursor.execute("""SELECT competition_id, competition_name FROM competitions WHERE parent_id IS NULL OR parent_id = '' """)
        columns = [col[0] for col in mycursor.description]
        df7 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Distribution by Category & Type")
            st.dataframe(df6)
        with col2:
            st.subheader("Top-Level Competitions (No Parent)")
            if df7.empty:
                st.warning("No top-level competitions found in current dataset.")
            else:
                st.dataframe(df7)

    except Exception as e:
        st.error(f"Database Error: {e}")
    finally:
        if 'mycursor' in locals(): mycursor.close()
        if 'connection' in locals(): connection.close()
    #finally:
    #try:
     #   mycursor.close()
      #  connection.close()
    #except:
     #   pass

#PAGE 2: VENUES & COMPLEXES
elif page == "📍 Venues & Complexes":
    st.title("📍 Venues & Complexes Dashboard")
    try:
        connection, mycursor = get_db_connection()

        # Query all venues
        mycursor.execute("SELECT * FROM venues")
        columns = [col[0] for col in mycursor.description]
        venues_df = pd.DataFrame(mycursor.fetchall(), columns=columns)
        st.sidebar.metric("Total Venues", venues_df["venue_id"].count())
       
        # Country filter
        countries = venues_df["country_name"].unique().tolist()
        if len(countries) == 1:
            st.sidebar.info("Current dataset contains venue data primarily for USA.")
        country_selected = st.sidebar.selectbox("Select Country", ["-- Select --"] + sorted(countries))
        if country_selected != "-- Select --":
            mycursor.execute("SELECT venue_name FROM venues WHERE country_name = ?", (country_selected,))
            filtered_venues = pd.DataFrame(mycursor.fetchall(), columns=["Venue Name"])
        
            st.subheader(f"Venues in {country_selected}")
            st.dataframe(filtered_venues)
        else:
            st.sidebar.info("Please select a country.")
        
        # Venue & Complex Details
        # Query 1: Venues with Complexes
        mycursor.execute("""SELECT v.venue_id, v.venue_name, v.city_name, v.country_name, 
                              v.timezone, c.complexes_name FROM venues v JOIN complexes c ON v.complexes_id = c.complexes_id""")
        columns = [col[0] for col in mycursor.description]
        df1 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        # Query 2: Venue Count by Complex
        mycursor.execute("""SELECT c.complexes_name, COUNT(v.venue_id) AS venue_count FROM complexes c LEFT JOIN venues v ON c.complexes_id = v.complexes_id 
                            GROUP BY c.complexes_name""")
        columns = [col[0] for col in mycursor.description]
        df2 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("List all venues along with their associated complex name")
            if df1.empty:
                st.warning("No venue-complex relationships found in current dataset.")
            else:
                st.dataframe(df1)
        with col2:
            st.subheader("Count the number of venues in each complex")
            st.dataframe(df2)
        # Query 3 : Get details of venues in a specific country 
        mycursor.execute("SELECT DISTINCT country_name FROM venues")
        country_list = [row[0] for row in mycursor.fetchall() if row[0] is not None]
        st.write("Loaded country_list:", country_list)
        options = ["-- Select a country --"] + country_list
        selected_country = st.sidebar.selectbox("Select a Country", options)
        df3 = pd.DataFrame()
        if selected_country != "-- Select a country --":
                mycursor.execute("""SELECT venue_id, venue_name, city_name, country_name, timezone FROM venues WHERE country_name = ?""", (selected_country,))
                columns = [col[0] for col in mycursor.description]
                df8 = pd.DataFrame(mycursor.fetchall(), columns=columns)
                st.subheader(f"Venues in Country: {selected_country}")
                st.dataframe(df3)
        else:
                st.info("Please select a country.")

        # Query 4:Identify all venues and their timezones"
        mycursor.execute("""SELECT venue_id, venue_name, timezone FROM venues""")
        columns = [col[0] for col in mycursor.description]
        df4 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        # Query 5:Find complexes that have more than one venue
        mycursor.execute("""SELECT c.complexes_name, COUNT(v.venue_id) AS venue_count FROM venues v JOIN complexes c 
                ON v.complexes_id=c.complexes_id GROUP BY c.complexes_name HAVING COUNT(v.venue_id)>1""")
        columns = [col[0] for col in mycursor.description]
        df5 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Identify all venues and their timezones")
            st.dataframe(df4)
        with col2:
            st.subheader("Find complexes that have more than one venue")
            if df5.empty:
                st.info("No complexes with multiple venues found in the current dataset.")
            else:
                st.dataframe(df5)

            fig = px.bar(df5.head(10), x="complexes_name", y="venue_count",title="Complexes with Multiple Venues", text="venue_count")

            fig.update_layout(xaxis_title="Complex Name", yaxis_title="Venue Count")

            st.plotly_chart(fig, use_container_width=True)
       
        # Query 6:Number of Venues Grouped by Country
        mycursor.execute("""SELECT country_name, COUNT(venue_name) AS venue_count FROM venues GROUP BY country_name ORDER BY country_name""")
        columns = [col[0] for col in mycursor.description]
        df6 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        st.subheader("Number of Venues Grouped by Country")
        st.dataframe(df6)
        fig = px.bar(df6, x="country_name",y="venue_count",title="Number of Venues by Country",text="venue_count")
        fig.update_layout(xaxis_title="Country",yaxis_title="Number of Venues")
        st.plotly_chart(fig, use_container_width=True)

        # Query 7:Venues in Complex
        mycursor.execute("SELECT DISTINCT complexes_name FROM complexes")
        complex_names = [row[0] for row in mycursor.fetchall()]

        st.write("Loaded complex_names:", complex_names)
        options = ["-- Select a complex --"] + complex_names
        selected_complex = st.sidebar.selectbox("Select a Complex", options)

        df7 = pd.DataFrame()
        if selected_complex != "-- Select a complex --":
            mycursor.execute("""SELECT c.complexes_name, v.venue_id, v.venue_name FROM venues v JOIN complexes c ON v.complexes_id = c.complexes_id 
                     WHERE c.complexes_name = ?""", (selected_complex,))
            columns = [col[0] for col in mycursor.description]
            df7 = pd.DataFrame(mycursor.fetchall(), columns=columns)
            st.subheader(f"Venues in Complex: {selected_complex}")
            st.dataframe(df7)

    except Exception as e:
        st.error(f"Database Error: {e}")
    finally:
        if 'mycursor' in locals(): mycursor.close()
        if 'connection' in locals(): connection.close()

    
    # PAGE 3: COMPETITOR RANKINGS
elif page == "🎾 Competitor Rankings":
    st.title("🎾 Competitor Rankings Dashboard")
    try:
        connection, mycursor = get_db_connection()

        # SEARCH COMPETITOR
        st.subheader("🔍 Search Competitor")
        search_name = st.text_input("Enter Competitor Name")
        if search_name:
            query = """SELECT c.name,c.country,r.rank_name,r.points FROM competitors c
                        JOIN ranking r ON c.competitor_id = r.competitor_id WHERE c.name LIKE ?"""
            mycursor.execute(query, ('%' + search_name + '%',))
            columns = [col[0] for col in mycursor.description]
            search_df = pd.DataFrame(mycursor.fetchall(), columns=columns)

            if search_df.empty:
                st.warning("No competitor found.")
            else:
                st.dataframe(search_df)
            
         # RANK FILTER
        st.subheader("🏅 Filter Competitors by Rank")
        rank_limit = st.slider("Select Rank Range",1,100,10)
        query = """SELECT c.name, r.rank_name, r.points FROM competitors c JOIN ranking r ON c.competitor_id = r.competitor_id 
                        WHERE r.rank_name <= ? ORDER BY r.rank_name ASC"""
        mycursor.execute(query, (rank_limit,))
        columns = [col[0] for col in mycursor.description]
        rank_filter_df = pd.DataFrame(mycursor.fetchall(),columns=columns)
        st.dataframe(rank_filter_df)

        # Query competitors
        mycursor.execute("SELECT * FROM competitors")
        columns = [col[0] for col in mycursor.description]
        competitors_df = pd.DataFrame(mycursor.fetchall(), columns=columns)
        st.sidebar.metric("Total Competitors", competitors_df["name"].count())
        # Filter by country
        countries = competitors_df["country"].unique().tolist()
        selected_country = st.sidebar.selectbox("Select Country", ["-- Select --"] + sorted(countries))
        
        if selected_country != "-- Select --":
            mycursor.execute("SELECT name FROM competitors WHERE country = ?", (selected_country,))
            country_comp_df = pd.DataFrame(mycursor.fetchall(), columns=["Competitor Name"])
            st.sidebar.dataframe(country_comp_df)

            mycursor.execute("""SELECT c.country, COUNT(c.name) AS total_competitors, SUM(r.points) AS total_points FROM competitors c JOIN ranking r 
                     ON c.competitor_id = r.competitor_id WHERE c.country = ? GROUP BY c.country""",(selected_country,))
            df4 = pd.DataFrame(mycursor.fetchall(), columns=["Country", "Total Competitors", "Total Points"])

            st.subheader("Total Points and Competitors from country_selected")
            st.dataframe(df4.head(100))

         # Query 1:Get all competitors with their rank and points
        mycursor.execute("""SELECT c.competitor_id, c.name, r.rank_name, r.points FROM competitors c 
                 LEFT JOIN ranking r ON c.competitor_id = r.competitor_id ORDER BY r.rank_name""")
        columns = [col[0] for col in mycursor.description]
        df1 = pd.DataFrame(mycursor.fetchall(), columns=columns)
        # Query 2:Find competitors ranked in the top 5
        mycursor.execute("""SELECT c.competitor_id, c.name, r.rank_name, r.points FROM competitors c JOIN ranking r
                 ON c.competitor_id = r.competitor_id WHERE r.rank_name BETWEEN 1 AND 5 ORDER BY r.rank_name ASC, r.points DESC""")
        columns = [col[0] for col in mycursor.description]
        df2 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("All Competitor Rankings")
            st.dataframe(df1.head(100))
        with col2:
            st.subheader("Top 5 Competitors")
            st.dataframe(df2.head(100))

        fig = px.bar(df2, x="name", y="points", text="points", title="Top 5 Competitors by Points")
        fig.update_layout(xaxis_title="Players", yaxis_title="Points", xaxis_tickangle=-30)
        st.plotly_chart(fig, use_container_width=True)

        # Query 3:Competitors with Stable Ranking (No Movement)
        mycursor.execute("""SELECT c.competitor_id,c.name, r.rank_name, r.points FROM competitors c LEFT JOIN ranking r
                 ON c.competitor_id=r.competitor_id WHERE r.movement=0 ORDER BY r.rank_name""")
        columns = [col[0] for col in mycursor.description]
        df3 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        st.subheader("Competitors with Stable Ranking")
        st.dataframe(df3.head(100))
          
        # Query 5:Count the number of competitors per country
        mycursor.execute("""SELECT c.country, COUNT(*) AS competitor_count FROM competitors AS c GROUP BY  c.country ORDER BY competitor_count DESC""")
        columns = [col[0] for col in mycursor.description]
        df5 = pd.DataFrame(mycursor.fetchall(), columns=columns)
        # Query 6:Find competitors with the highest points in the current week
        mycursor.execute("""SELECT c.competitor_id, c.name, r.rank_name, r.points AS max_points_scored FROM competitors c JOIN ranking r 
                 ON c.competitor_id = r.competitor_id WHERE r.points = (SELECT MAX(points) FROM ranking)""")
        columns = [col[0] for col in mycursor.description]
        df6 = pd.DataFrame(mycursor.fetchall(), columns=columns)

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Count the number of competitors per country")
            st.dataframe(df5.head(100))
        with col2:
            st.subheader("Find competitors with the highest points in the current week")
            st.dataframe(df6.head(100))
        
        fig = px.bar(df5.head(20), x="country",y="competitor_count", text="competitor_count", title="Top Countries by Number of Competitors")
        fig.update_layout(xaxis_title="Country", yaxis_title="Number of Competitors", xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)

        total_players = competitors_df["name"].count()
        top_rank = df1["rank_name"].min()
        max_points = df6["max_points_scored"].max()

        k1, k2, k3 = st.columns(3)

        k1.metric("🎾 Total Players", total_players)
        k2.metric("🏅 Best Rank", top_rank)
        k3.metric("🔥 Highest Points", max_points)

    except Exception as e:
        st.error(f"Database Error: {e}")
    finally:
        if 'mycursor' in locals(): mycursor.close()
        if 'connection' in locals(): connection.close()

elif page == "📊 Analysis":
    st.title("📊 Analytical Insights & Advanced Queries")

    try:
        connection, mycursor = get_db_connection()
        st.sidebar.metric("Total Competitors", pd.read_sql("SELECT COUNT(*) FROM competitors", connection).iloc[0,0])
        st.sidebar.metric("Total Competitions", pd.read_sql("SELECT COUNT(*) FROM competitions", connection).iloc[0,0])

        # Right column for main query selection
        _, col_main = st.columns([1, 3]) 
        #_, col_main, _ = st.columns([1,4,1])
        with col_main:
            query_options = [
                "1. Top 10 Competitors by Points",
                "2. Competition Types",
                "3. Category-wise Competition Count",
                "4. Categories with Highest Competitions",
                "5. Countries with Most Players",
                "6. Complexes Hosting Most Events",
                "7. Weekly Rank Movements",
                "8. Find competitors ranked in the top 5",
                "9. Countries with Maximum Venues",
                "10. Count the number of competitors per country"
            ]
            selected_query = st.selectbox("Select Analysis Query", query_options)

            if selected_query == "1. Top 10 Competitors by Points":
                mycursor.execute("""SELECT c.name, r.points FROM competitors c 
                                    JOIN ranking r ON c.competitor_id = r.competitor_id 
                                    ORDER BY r.points DESC LIMIT 10""")
                columns = [col[0] for col in mycursor.description]
                df = pd.DataFrame(mycursor.fetchall(), columns=columns)
                st.subheader("Top 10 Competitors by Points")
                st.dataframe(df)

                fig = px.bar(df, x="name", y="points", title="Top 10 Competitors by Points", text="points")
                st.plotly_chart(fig, use_container_width=True)

            elif selected_query == "2. Competition Types":
                mycursor.execute("""SELECT parent_id AS competition_type, COUNT(*) AS total_competitions FROM competitions GROUP BY parent_id ORDER BY total_competitions DESC""")
                columns = [col[0] for col in mycursor.description]
                df = pd.DataFrame(mycursor.fetchall(), columns=columns)
                st.subheader("Competition Types Distribution")
                st.dataframe(df)

                fig = px.bar(df, x="competition_type", y="total_competitions", title="Competition Types Distribution", text="total_competitions")
                st.plotly_chart(fig, use_container_width=True)

            elif selected_query == "3. Category-wise Competition Count":
                mycursor.execute("""SELECT cat.category_name, COUNT(comp.competition_id) AS competition_count 
                       FROM categories cat 
                       LEFT JOIN competitions comp ON cat.category_id = comp.category_id 
                       GROUP BY cat.category_name""")
                columns = [col[0] for col in mycursor.description]
                df = pd.DataFrame(mycursor.fetchall(), columns=columns)
                st.subheader("Category-wise Competition Count")
                st.dataframe(df)

            elif selected_query == "4. Categories with Highest Competitions":
                mycursor.execute("""SELECT cat.category_name, COUNT(comp.competition_id) AS total
                                    FROM categories cat
                                    JOIN competitions comp ON cat.category_id = comp.category_id
                                    GROUP BY cat.category_name ORDER BY total DESC""")
                columns = [col[0] for col in mycursor.description]
                df = pd.DataFrame(mycursor.fetchall(), columns=columns)
                st.subheader("Categories with Highest Competitions")
                st.dataframe(df)

            elif selected_query == "5. Countries with Most Players":
                mycursor.execute("""SELECT country, COUNT(*) as total_players
                                    FROM competitors
                                    GROUP BY country ORDER BY total_players DESC LIMIT 10""")
                columns = [col[0] for col in mycursor.description]
                df = pd.DataFrame(mycursor.fetchall(), columns=columns)
                st.subheader("Countries with Most Registered Players")
                st.dataframe(df)

            elif selected_query == "6. Complexes Hosting Most Events":
                mycursor.execute("""SELECT c.complexes_id, c.complexes_name, COUNT(v.venue_id) AS total_venues FROM complexes c LEFT JOIN venues v
                                ON c.complexes_id = v.complexes_id GROUP BY c.complexes_id, c.complexes_name  ORDER BY total_venues DESC LIMIT 10""")
                columns = [col[0] for col in mycursor.description]
                df = pd.DataFrame(mycursor.fetchall(), columns=columns)
                st.subheader("Top Complexes by Venue Count")
                if df.empty:
                    st.warning("No complexes or venue mapping data available.")
                else:
                    st.dataframe(df)

            elif selected_query == "7. Weekly Rank Movements":
                mycursor.execute("""SELECT c.name, r.rank_name, r.movement FROM ranking r 
                                    JOIN competitors c ON r.competitor_id = c.competitor_id 
                                    WHERE r.movement != 0 ORDER BY ABS(r.movement) DESC LIMIT 15""")
                columns = [col[0] for col in mycursor.description]
                df = pd.DataFrame(mycursor.fetchall(), columns=columns)
                st.subheader("Top Weekly Rank Movements")
                st.dataframe(df)

            elif selected_query == "8. Find competitors ranked in the top 5":
                mycursor.execute("""SELECT c.competitor_id, c.name, r.rank_name, r.points FROM competitors c JOIN ranking r
                 ON c.competitor_id = r.competitor_id WHERE r.rank_name BETWEEN 1 AND 5 ORDER BY r.rank_name ASC, r.points DESC""")
                columns = [col[0] for col in mycursor.description]
                df = pd.DataFrame(mycursor.fetchall(), columns=columns)
                st.subheader("competitors ranked in the top 5")
                st.dataframe(df)

            elif selected_query == "9. Countries with Maximum Venues":
                mycursor.execute("""SELECT country_name, COUNT(*) as total_venues FROM venues GROUP BY country_name ORDER BY total_venues DESC LIMIT 10""")
                columns = [col[0] for col in mycursor.description]
                df = pd.DataFrame(mycursor.fetchall(), columns=columns)
                st.subheader("Countries with Maximum Venues")
                st.dataframe(df)

            elif selected_query ==  "10. Count the number of competitors per country":
                st.write("Entered block: counting competitors per country")
                mycursor.execute("""SELECT c.country, COUNT(*) AS competitor_count FROM competitors AS c GROUP BY c.country ORDER BY competitor_count DESC""")
                rows = mycursor.fetchall()
                st.write("Rows fetched:", len(rows))
                columns = [col[0] for col in mycursor.description]
                df = pd.DataFrame(rows, columns=columns)
                st.write("DataFrame columns:", df.columns.tolist())
                st.write(df)

                if df.empty:
                     st.warning("No competitor data available.")
                else:
                     st.subheader("Count of Competitors by Country")
                     st.dataframe(df)

                     fig = px.bar(df.head(10), x="country", y="competitor_count", title="Top Countries by Competitor Count", text="competitor_count" )
                     fig.update_layout(xaxis_title="Country", yaxis_title="Competitor Count")
                     st.plotly_chart(fig, use_container_width=True)

    except Exception as e:
        st.error(f"Database Error: {e}")
    finally:
        if 'mycursor' in locals(): mycursor.close()
        if 'connection' in locals() : connection.close()




