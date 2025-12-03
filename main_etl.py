
#PARTE 3 - Pipeline ETL Completo
#Script principal que ejecuta el pipeline completo de Extracción, Transformación y Carga.
#Ejecutar con: python main_etl.py


import os
import requests
import json
import sqlite3
from typing import Optional



# CONFIGURACIÓN

BASE_URL = "https://swapi.py4e.com/api/"

folders = ["data/raw", "data/processed", "db"]
for folder in folders:
    os.makedirs(folder, exist_ok=True)


# EXTRACCIÓN (E)

def fetch_swapi_resource(resource: str) -> list:
   
    base_url = f"{BASE_URL}{resource}/"
    results = []
    url = base_url
    
    print(f"Extrayendo {resource}...")
    
    while url:
        response = requests.get(url)
        data = response.json()
        results.extend(data.get("results", []))
        url = data.get("next")  # siguiente página
    
    print(f"   {len(results)} registros extraídos")
    return results


def extract_all_data():
    print("\n" + "=" * 50)
    print("FASE 1: EXTRACCIÓN")
    print("=" * 50)
    
    people = fetch_swapi_resource("people")
    with open("data/raw/people.json", "w", encoding="utf-8") as f:
        json.dump(people, f, indent=4)
  
    planets = fetch_swapi_resource("planets")
    with open("data/raw/planets.json", "w", encoding="utf-8") as f:
        json.dump(planets, f, indent=4)
    
    films = fetch_swapi_resource("films")
    with open("data/raw/films.json", "w", encoding="utf-8") as f:
        json.dump(films, f, indent=4)
    
    print("\n Extracción completada. Archivos guardados en data/raw/")
    return people, planets, films


# TRANSFORMACIÓN (T)


def extract_id_from_url(url: Optional[str]) -> Optional[int]:
    """
    Extrae el ID de una URL de SWAPI.
    
    Ejemplo: https://swapi.py4e.com/api/people/1/ → 1
    """
    if url is None:
        return None
    try:
        return int(url.rstrip("/").split("/")[-1])
    except:
        return None


def transform_people(raw_people: list) -> list:
    clean_people = []
    
    for p in raw_people:
        try:
            height = int(p.get("height")) if p.get("height", "").isdigit() else None
        except:
            height = None
        
        mass_raw = p.get("mass", "").replace(",", "").strip()
        try:
            mass = float(mass_raw) if mass_raw.replace('.', '', 1).isdigit() else None
        except:
            mass = None
        
        processed = {
            "id": extract_id_from_url(p["url"]),
            "name": p.get("name"),
            "height": height,
            "mass": mass,
            "gender": p.get("gender"),
            "birth_year": p.get("birth_year"),
            "planet_id": extract_id_from_url(p.get("homeworld"))
        }
        
        clean_people.append(processed)
    
    return clean_people


def transform_planets(raw_planets: list) -> list:
    clean_planets = []
    
    for p in raw_planets:
        processed = {
            "id": extract_id_from_url(p["url"]),
            "name": p.get("name"),
            "climate": p.get("climate"),
            "terrain": p.get("terrain"),
            "population": p.get("population")
        }
        clean_planets.append(processed)
    
    return clean_planets


def transform_films(raw_films: list) -> list:
    clean_films = []
    
    for f_ in raw_films:
        processed = {
            "id": extract_id_from_url(f_["url"]),
            "title": f_.get("title"),
            "episode_id": f_.get("episode_id"),
            "director": f_.get("director"),
            "release_date": f_.get("release_date")
        }
        clean_films.append(processed)
    
    return clean_films


def transform_people_films(raw_people: list) -> list:
    people_films = []
    
    for p in raw_people:
        person_id = extract_id_from_url(p["url"])
        
        for film_url in p.get("films", []):
            film_id = extract_id_from_url(film_url)
            
            people_films.append({
                "person_id": person_id,
                "film_id": film_id
            })
    
    return people_films


def transform_all_data(raw_people: list, raw_planets: list, raw_films: list):
    print("\n" + "=" * 50)
    print("FASE 2: TRANSFORMACIÓN")
    print("=" * 50)
    
    clean_people = transform_people(raw_people)
    print(f"   People transformados: {len(clean_people)} registros")
    
    clean_planets = transform_planets(raw_planets)
    print(f"   Planets transformados: {len(clean_planets)} registros")
    
    clean_films = transform_films(raw_films)
    print(f"   Films transformados: {len(clean_films)} registros")
    
    people_films = transform_people_films(raw_people)
    print(f"   People-Films relaciones creadas: {len(people_films)} registros")
    
    with open("data/processed/people.json", "w", encoding="utf-8") as f:
        json.dump(clean_people, f, indent=4)
    
    with open("data/processed/planets.json", "w", encoding="utf-8") as f:
        json.dump(clean_planets, f, indent=4)
    
    with open("data/processed/films.json", "w", encoding="utf-8") as f:
        json.dump(clean_films, f, indent=4)
    
    with open("data/processed/people_films.json", "w", encoding="utf-8") as f:
        json.dump(people_films, f, indent=4)
    
    print("\n✓ Transformación completada. Archivos guardados en data/processed/")
    return clean_people, clean_planets, clean_films, people_films


# CARGA (L)


def create_database():
    print("\n" + "=" * 50)
    print("FASE 3: CARGA")
    print("=" * 50)
    
    conn = sqlite3.connect("db/starwars.db")
    
    with open("db/schema.sql", "r") as f:
        schema = f.read()
    
    conn.executescript(schema)
    conn.commit()
    conn.close()
    
    print("  Base de datos creada y schema ejecutado")


def load_planets(planets: list):
    conn = sqlite3.connect("db/starwars.db")
    
    conn.execute("DELETE FROM planets")
    
    for p in planets:
        conn.execute("""
            INSERT INTO planets (id, name, climate, terrain, population)
            VALUES (?, ?, ?, ?, ?)
        """, (
            p["id"],
            p["name"],
            p["climate"],
            p["terrain"],
            p["population"]
        ))
    
    conn.commit()
    conn.close()
    print(f"  ✓ Planets cargados: {len(planets)} registros")


def load_films(films: list):
    conn = sqlite3.connect("db/starwars.db")
    
    conn.execute("DELETE FROM films")
    
    for f_ in films:
        conn.execute("""
            INSERT INTO films (id, title, episode_id, director, release_date)
            VALUES (?, ?, ?, ?, ?)
        """, (
            f_["id"],
            f_["title"],
            f_["episode_id"],
            f_["director"],
            f_["release_date"]
        ))
    
    conn.commit()
    conn.close()
    print(f"  ✓ Films cargados: {len(films)} registros")


def load_people(people: list):
    conn = sqlite3.connect("db/starwars.db")
    
    conn.execute("DELETE FROM people")
    
    for p in people:
        conn.execute("""
            INSERT INTO people (id, name, height, mass, gender, birth_year, planet_id)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            p["id"],
            p["name"],
            p["height"],
            p["mass"],
            p["gender"],
            p["birth_year"],
            p["planet_id"]
        ))
    
    conn.commit()
    conn.close()
    print(f"  ✓ People cargados: {len(people)} registros")


def load_people_films(people_films: list):
    conn = sqlite3.connect("db/starwars.db")
    
    conn.execute("DELETE FROM people_films")
    
    for row in people_films:
        conn.execute("""
            INSERT INTO people_films (person_id, film_id)
            VALUES (?, ?)
        """, (
            row["person_id"],
            row["film_id"]
        ))
    
    conn.commit()
    conn.close()
    print(f"  ✓ People-Films cargados: {len(people_films)} registros")


def load_all_data(clean_people: list, clean_planets: list, clean_films: list, people_films: list):
    create_database()
    
    print("  Limpiando datos existentes...")
    conn = sqlite3.connect("db/starwars.db")
    conn.execute("DELETE FROM people_films")
    conn.execute("DELETE FROM people")
    conn.execute("DELETE FROM planets")
    conn.execute("DELETE FROM films")
    conn.commit()
    conn.close()
    
    load_planets(clean_planets)
    load_films(clean_films)
    load_people(clean_people)
    load_people_films(people_films)
    
    print("\n✓ Carga completada")


def verify_load():
    conn = sqlite3.connect("db/starwars.db")
    
    tables = ["planets", "people", "films", "people_films"]
    
    print("\n" + "=" * 50)
    print("VERIFICACIÓN DE CARGA")
    print("=" * 50)
    
    for table in tables:
        result = conn.execute(f"SELECT COUNT(*) FROM {table}")
        count = result.fetchone()[0]
        print(f"  {table.upper()}: {count} registros")
    
    conn.close()

# PIPELINE PRINCIPAL


def main():
    print("\n" + "=" * 50)
    print("PIPELINE ETL - STAR WARS DATA")
    print("=" * 50)
    
    try:
        raw_people, raw_planets, raw_films = extract_all_data()
        
        clean_people, clean_planets, clean_films, people_films = transform_all_data(
            raw_people, raw_planets, raw_films
        )
        
        load_all_data(clean_people, clean_planets, clean_films, people_films)
        
        verify_load()
        
        print("\n" + "=" * 50)
        print("PIPELINE ETL COMPLETADO EXITOSAMENTE")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n Error en el pipeline: {e}")
        raise


if __name__ == "__main__":
    main()

