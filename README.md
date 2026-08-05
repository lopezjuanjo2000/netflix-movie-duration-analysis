# Netflix Movies Duration Analysis Across Decades 🎬📊

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Library-Pandas-cyan.svg?style=flat-square&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Library-Matplotlib-lightgrey.svg?style=flat-square)](https://matplotlib.org/)
[![Language](https://img.shields.io/badge/Language-Spanish%20/%20English-green.svg?style=flat-square)](#)

**EN:** An automated Python data analysis and visualization pipeline built to analyze historical trends in movie durations across decades within the Netflix catalog. Expanded from an initial DataCamp exercise into an end-to-end data processing script that generates and exports custom tables and bar charts as PNG reports.

**ES:** Un sistema automatizado de análisis y visualización de datos en Python, diseñado para analizar las tendencias históricas en la duración de las películas en el catálogo de Netflix a lo largo de las décadas . Este proyecto, que comenzó como un ejercicio en DataCamp, se ha convertido en un script de procesamiento de datos integral que genera y exporta tablas y gráficos de barras personalizados como informes PNG.

---

## 📌 Project Overview & Key Features

* **Decade Feature Engineering:** Computes release decades from movie release years (`release_decade = release_year // 10 * 10`).
* **Statistical Metrics Aggregation:** Grouped duration data by decade to calculate Mode (most common duration), Median, Minimum (shortest movies), and Maximum (longest movies).
* **Automated Report & Chart Generation:** Programmed two modular Python functions using Matplotlib to format and save output visual assets automatically.

---

## 📈 Analysis & Visual Outputs

### 1. Common & Median Movie Durations

The script calculates statistical central tendencies (Mode and Median) to observe how runtime trends evolved over time:

| Most Common Duration by Decade | Median Duration by Decade |
| :---: | :---: |
| ![Most Common Duration](common_duration_decades.png) | ![Median Duration](median_duration_decades.png) |

---

### 2. Outliers: Shortest and Longest Movies

The pipeline identifies the minimum and maximum runtime records per decade and renders them into custom exported table graphics:

#### 🔻 Shortest Movies by Decade
![Shortest Movies Table](shortest_movies.png)

#### 🔺 Longest Movies by Decade
![Longest Movies Table](longest_movies.png)

---

## 💡 Key Data Insights & Outlier Analysis

* **Runtime Trend Over Time:** Movie durations peaked in the 1960s with a median duration of ~141 minutes, before stabilizing into a standard range of 90–110 minutes in recent decades.
* **The 2020 Duration Anomaly (1-Minute Outlier):** 
  * The dataset shows a sharp drop in both the minimum runtime and the most common duration (mode) for the 2020 decade down to **1 minute**.
  * **Analytical Context:** This behavior is driven by data granularity/type imbalance within the catalog, where short-form promotional content (such as movie trailers, teasers, and short special clips) was categorized alongside feature films.
 
---

## ⚙️ Technical Implementation

The repository includes custom export functions (`export_table_png` and `export_bar_chart_png`) that handle Matplotlib layout customization, axis removal, bar labeling, and high-DPI image saving (`dpi=300`):

```python
# Custom function snippet for table generation and export
def export_table_png(df, nombre_archivo, titulo):
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.axis('off')
    ax.set_title(titulo)
    tabla = ax.table(colLabels=['Release Decade', 'Movie Title', 'Duration (minutes)'], 
                     cellText=df.values, loc='center', bbox=[0, 0, 1, 1], colWidths=[0.2, 0.6, 0.2])
    tabla.auto_set_font_size(False)
    tabla.set_fontsize(8)
    plt.savefig(nombre_archivo, bbox_inches='tight', dpi=300)
    plt.close()
```

---

## 🛠️ How to Run

1. **Prerequisites:** Make sure you have pandas and matplotlib installed.
2. **Execution:** Clone this repository and run the Python file.

---

## 👤 Author
* **Juan José Lopez Correa** - *AI Data Analyst & Aspiring Data Scientist* - [LinkedIn](https://www.linkedin.com/in/juan-jose-lopez-correa-43898b284/)
