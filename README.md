# Proyecto Final - Segmentación de Clientes RFM con K-Means

## Descripción

Este proyecto realiza una segmentación de clientes del Taller Donald utilizando la metodología RFM (Recency, Frequency, Monetary) y el algoritmo K-Means.

El objetivo es identificar grupos de clientes con comportamientos similares para apoyar la toma de decisiones de negocio, clasificándolos en:

- Clientes VIP
- Clientes Leales
- Clientes Regulares
- Clientes Inactivos

---

## Tecnologías utilizadas

- Python 3.12
- SQL Server
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- PyODBC
- Jupyter Notebook
- Power BI

---

## Configuración del entorno

Crear un archivo `.env` en la raíz del proyecto:

```env
DB_SERVER=TU_SERVIDOR
DB_NAME=DonaldV2
```

---

## Instalación de dependencias

```bash
pip install -r requirements.txt
```

---

## Ejecución del proyecto

Ejecutar los scripts en el siguiente orden:

### 1. Extraer datos desde SQL Server

```bash
python codigo/extraerRFM.py
```

Genera:

```text
datos/clientesRFM.csv
```

---

### 2. Preparar y escalar los datos

```bash
python codigo/prepararDatos.py
```

Genera:

```text
datos/clientesRFM_preparado.csv
```

---

### 3. Evaluar valores de K

```bash
python codigo/evaluarClusters.py
```

Genera:

```text
resultados/evaluacionClusters.csv
graficas/metodo_elbow.png
graficas/silhouette_por_k.png
```

---

### 4. Aplicar segmentación K-Means

```bash
python codigo/segmentarClientes.py
```

Genera:

```text
resultados/clientesClusterizados.csv
resultados/resumenClusters.csv
```

---

## Notebook de análisis

El análisis exploratorio y la interpretación de resultados se encuentran en:

```text
notebooks/01_obtenerDatos.ipynb
```

Este notebook incluye:

- Carga de datos segmentados
- Cantidad de clientes por segmento
- Perfil promedio RFM
- Gráficas de Frecuencia, Proximidad y Valor Monetario
- Top clientes VIP
- Top clientes Inactivos
- Interpretación de segmentos
- Conclusiones del análisis

---

## Segmentos obtenidos

Los clientes fueron clasificados en cuatro grupos:

### Clientes VIP

- Alta frecuencia
- Alto valor monetario
- Baja proximidad

### Clientes Leales

- Frecuencia alta
- Valor monetario importante
- Potencial para convertirse en VIP

### Clientes Regulares

- Comportamiento promedio
- Oportunidad para campañas de crecimiento

### Clientes Inactivos

- Mucho tiempo sin visitar el taller
- Posibles candidatos para campañas de recuperación

---

## Integración con Power BI

El archivo preparado para visualización en Power BI es:

```text
resultados/clientesParaBI.csv
```

Este archivo contiene:

- CodigoCliente
- NombreCliente
- TipoCliente
- OrdenSegmento
- Frecuencia
- Proximidad
- ValorMonetario

---

## Resultados

Se analizaron aproximadamente:

```text
299,488 clientes
```
