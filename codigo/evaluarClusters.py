import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

df = pd.read_csv("datos/clientesRFM_preparado.csv")

X = df[
    [
        "Frecuencia_Escalada",
        "Proximidad_Escalada",
        "ValorMonetario_Escalado"
    ]
]

inercias = []
silhouettes = []
rangos_k = range(2, 11)

print("Evaluando diferentes valores de K...")

for k in rangos_k:
    print(f"Probando K={k}...")
    
    modelo = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )
    
    clusters = modelo.fit_predict(X)
    inercias.append(modelo.inertia_)

    silhouette = silhouette_score(
        X,
        clusters,
        sample_size=10000,
        random_state=42
    )
    
    silhouettes.append(silhouette)

resultados = pd.DataFrame({
    "K": list(rangos_k),
    "Inercia": inercias,
    "Silhouette": silhouettes
})

print("\nResultados:")
print(resultados)

resultados.to_csv(
    "resultados/evaluacionClusters.csv",
    index=False,
    encoding="utf-8-sig"
)

plt.figure(figsize=(8, 5))
plt.plot(resultados["K"], resultados["Inercia"], marker="o")
plt.title("Metodo Elbow para determinar K")
plt.xlabel("Numero de clusters")
plt.ylabel("Inercia")
plt.grid(True)
plt.savefig("graficas/metodo_elbow.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(8, 5))
plt.plot(resultados["K"], resultados["Silhouette"], marker="o")
plt.title("Silhouette Score por numero de clusters")
plt.xlabel("Numero de clusters")
plt.ylabel("Silhouette Score")
plt.grid(True)
plt.savefig("graficas/silhouette_por_k.png", dpi=300, bbox_inches="tight")
plt.show()

print("\nGraficas guardadas correctamente")