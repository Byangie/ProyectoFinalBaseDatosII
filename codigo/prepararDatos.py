import pandas as pd
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("datos/clientesRFM.csv")

print("Datos cargados:")
print(df.head())
print("\nCantidad de registros:", len(df))

# Revisar nulos
print("\nValores nulos:")
print(df.isnull().sum())
df = df.dropna()

# Seleccionar columnas numéricas para K-Means
columnas_rfm = ["Frecuencia", "Proximidad", "ValorMonetario"]

X = df[columnas_rfm]

# Escalar datos
scaler = StandardScaler()
X_escalado = scaler.fit_transform(X)

# Convertir datos escalados a DataFrame
df_escalado = pd.DataFrame(
    X_escalado,
    columns=["Frecuencia_Escalada", "Proximidad_Escalada", "ValorMonetario_Escalado"]
)

df_preparado = pd.concat([df.reset_index(drop=True), df_escalado], axis=1)

df_preparado.to_csv(
    "datos/clientesRFM_preparado.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nArchivo clientesRFM_preparado.csv generado correctamente")
print(df_preparado.head())