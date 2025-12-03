import streamlit as st
import sqlite3
import pandas as pd

# Conexión a la base de datos
def get_connection():
    return sqlite3.connect("db/starwars.db")

# Cargar tablas completas
@st.cache_data
def load_data():
    conn = get_connection()
    
    people = pd.read_sql("SELECT * FROM people", conn)
    planets = pd.read_sql("SELECT * FROM planets", conn)
    films = pd.read_sql("SELECT * FROM films", conn)
    pf = pd.read_sql("""
        SELECT person_id, film_id 
        FROM people_films
    """, conn)

    conn.close()
    return people, planets, films, pf

people, planets, films, people_films = load_data()


# Título del dashboard
st.title("Dashboard Star Wars – Proyecto ETL (SWAPI)")




# Filtros
st.sidebar.header("Filtros")

gender_filter = st.sidebar.selectbox(
    "Selecciona un género:",
    ["Todos"] + sorted(people["gender"].dropna().unique().tolist())
)

film_filter = st.sidebar.selectbox(
    "Selecciona una película:",
    ["Todas"] + films["title"].tolist()
)


# Aplicar filtro de género
filtered_people = people.copy()

if gender_filter != "Todos":
    filtered_people = filtered_people[filtered_people["gender"] == gender_filter]


# Aplicar filtro de película (JOIN con tabla puente)
if film_filter != "Todas":
    selected_film_id = films.loc[films["title"] == film_filter, "id"].iloc[0]
    
    character_ids = people_films.loc[
        people_films["film_id"] == selected_film_id, "person_id"
    ].tolist()
    
    filtered_people = filtered_people[filtered_people["id"].isin(character_ids)]

# Vista de tabla (visualización 1)
st.subheader("Personajes filtrados")
st.dataframe(filtered_people)

# Visualización 2: Distribución de alturas
st.subheader("Distribución de alturas (Height)")

st.bar_chart(filtered_people["height"].dropna())

# Visualización 3: Personajes por planeta
st.subheader("Número de personajes por planeta")

merged = filtered_people.merge(planets, left_on="planet_id", right_on="id", how="left")

planet_counts = merged["name_y"].value_counts()

st.bar_chart(planet_counts)

# Fin del dashboard
st.write("Dashboard generado con Streamlit + SQLite + SWAPI.")

