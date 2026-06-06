import pandas as pd
import pyodbc
from dotenv import load_dotenv
import os

load_dotenv()

server = os.getenv("DB_SERVER")
database = os.getenv("DB_NAME")

# Conexión
conexion = pyodbc.connect(
    f"DRIVER={{ODBC Driver 17 for SQL Server}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    f"Trusted_Connection=yes;"
    f"TrustServerCertificate=yes;"
)

print("Conexión exitosa")

# Leer consulta SQL
with open("sql/queryRFM.sql", "r", encoding="utf-8") as archivo:
    query = archivo.read()

print("Consulta cargada")

#Ejecuta el SQL
df = pd.read_sql(query, conexion)

print(f"Registros obtenidos: {len(df)}")

# Guardar CSV
df.to_csv(
    "datos/clientesRFM.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Archivo clientes_rfm.csv generado correctamente")

conexion.close()