-- PARTE 2 - Schema de Base de Datos Star Wars
-- Motor: SQLite
-- Descripción: Modelo de datos para almacenar información de personajes, planetas y películas de Star Wars

-- Tabla 1: planets
-- Contiene datos básicos de los planetas
CREATE TABLE IF NOT EXISTS planets (
    id INTEGER PRIMARY KEY,
    name TEXT,
    climate TEXT,
    terrain TEXT,
    population TEXT
);

-- Tabla 2: people
-- Datos de personajes con relación a planetas
CREATE TABLE IF NOT EXISTS people (
    id INTEGER PRIMARY KEY,
    name TEXT,
    height INTEGER,
    mass TEXT,
    gender TEXT,
    birth_year TEXT,
    planet_id INTEGER,
    FOREIGN KEY (planet_id) REFERENCES planets(id)
);

-- Tabla 3: films
-- Información de películas
CREATE TABLE IF NOT EXISTS films (
    id INTEGER PRIMARY KEY,
    title TEXT,
    episode_id INTEGER,
    director TEXT,
    release_date TEXT
);

-- Tabla 4: people_films
-- Tabla intermedia para relación muchos a muchos entre personas y películas
CREATE TABLE IF NOT EXISTS people_films (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    person_id INTEGER,
    film_id INTEGER,
    FOREIGN KEY (person_id) REFERENCES people(id),
    FOREIGN KEY (film_id) REFERENCES films(id)
);


