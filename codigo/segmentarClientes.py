import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score

df = pd.read_csv("datos/clientesRFM_preparado.csv")

# Variables para clustering
X = df[
    [
        "Frecuencia_Escalada",
        "Proximidad_Escalada",
        "ValorMonetario_Escalado"
    ]
]

# Aplicar K-Means
kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

print("Entrenando K-Means...")
df["Cluster"] = kmeans.fit_predict(X)

# Asignar nombres de negocio a los clusters
nombres_cluster = {
    0: "Clientes Regulares",
    1: "Clientes VIP",
    2: "Clientes Leales",
    3: "Clientes Inactivos"
}

df["TipoCliente"] = df["Cluster"].map(nombres_cluster)

print("Calculando métricas del modelo...")

silhouette = silhouette_score(
    X,
    df["Cluster"],
    sample_size=10000,
    random_state=42
)

davies_bouldin = davies_bouldin_score(X, df["Cluster"])

print("\nMetricas del modelo:")
print(f"Silhouette Score: {silhouette:.4f}")
print(f"Davies-Bouldin Index: {davies_bouldin:.4f}")

# Mostrar cantidad por cluster
print("\nCantidad de clientes por cluster:")
print(df["Cluster"].value_counts())

# Mostrar cantidad por tipo de cliente
print("\nCantidad de clientes por tipo:")
print(df["TipoCliente"].value_counts())

# Guardar resultado
df.to_csv(
    "resultados/clientesClusterizados.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nArchivo clientesClusterizados.csv generado correctamente")

# Resumen por cluster para interpretar
resumen = df.groupby(["Cluster", "TipoCliente"])[[
    "Frecuencia",
    "Proximidad",
    "ValorMonetario"
]].mean().round(2)

print("\nResumen promedio por cluster:")
print(resumen)

resumen.to_csv(
    "resultados/resumenClusters.csv",
    encoding="utf-8-sig"
)