## PARTE 5: Documentación Final

### Pasos para Instalar Dependencias

#### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

#### Instalación

1. **Clonar o descargar el proyecto**

2. **Crear un entorno virtual** (recomendado):
   ```bash
   python -m venv venv
   ```

3. **Activar el entorno virtual**:
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```
   - **Linux/Mac**:
     ```bash
     source venv/bin/activate
     ```

4. **Instalar las dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

#### Dependencias Principales

- `requests>=2.31.0`: Para realizar peticiones HTTP a la API SWAPI
- `pandas>=2.0.0`: Para manipulación y análisis de datos
- `streamlit>=1.28.0`: Para el dashboard interactivo
- `sqlite3`: Incluido en Python (no requiere instalación)

### Cómo Configurar la Base de Datos

#### Creación Automática

La base de datos se crea **automáticamente** al ejecutar el pipeline ETL. El script `main_etl.py`:
1. Crea la carpeta `db/` si no existe
2. Ejecuta el schema SQL desde `db/schema.sql`
3. Crea todas las tablas con sus relaciones

#### Ubicación del Schema

El script de creación de tablas se encuentra en:
- `db/schema.sql` (usado por el ETL)
- `sql/schema.sql` (copia)

### Cómo Ejecutar el ETL

#### Script Principal

Ejecuta el pipeline completo con un solo comando:

```bash
python main_etl.py
```

Este script ejecuta automáticamente:
1. **Extracción (E)**: Descarga datos de SWAPI y guarda en `data/raw/`
2. **Transformación (T)**: Limpia y transforma datos, guarda en `data/processed/`
3. **Carga (L)**: Inserta datos en SQLite (`db/starwars.db`)
4. **Verificación**: Muestra conteo de registros por tabla



### Cómo Levantar el Dashboard

1. **Asegúrate de haber ejecutado el pipeline ETL** (ver sección anterior)

2. **Ejecutar Streamlit** desde la raíz del proyecto (Importante):
   ```bash
   streamlit run dashboard/app.py    
   ```

3. **Abrir en el navegador**: Streamlit abrirá automáticamente el dashboard en `http://localhost:8501`



##  Documentación Adicional

### Notebooks del Proyecto

- **PARTE_1_Caso_Uso_y_Fuente.ipynb**: Descripción del caso de uso y fuente de datos
- **PARTE_2_Modelo_Datos.ipynb**: Diseño del modelo de datos y diagrama de relaciones
- **PARTE_3_ETL_Pipeline.ipynb**: Implementación completa del pipeline ETL

### Archivos SQL

- `db/schema.sql`: Script de creación de tablas (usado por el ETL)
- `sql/schema.sql`: Copia del schema


