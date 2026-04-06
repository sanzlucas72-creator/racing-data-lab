# Racing Club Data Lab

> Análisis de datos aplicado al fútbol argentino, con foco en Racing Club de Avellaneda.

**Autor:** Lucas Sanz — Data Analyst | Buenos Aires, Argentina  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-lucas--matias--sanz-0077B5?style=flat&logo=linkedin)](https://www.linkedin.com/in/lucas-matias-sanz-b0960a279/)
[![GitHub](https://img.shields.io/badge/GitHub-sanzlucas72--creator-181717?style=flat&logo=github)](https://github.com/sanzlucas72-creator)

---

## Sobre el proyecto

**Racing Club Data Lab** traduce estadísticas de partido en visualizaciones claras y métricas derivadas que aporten valor analítico real. Cada análisis incluye datos crudos, código Python reproducible y gráficos interactivos publicados como página web.

El contenido está orientado a analistas de datos, periodistas deportivos y cualquier persona interesada en la intersección entre fútbol y ciencia de datos.

---

## Análisis publicados

| # | Partido | Competencia | Fecha | Demo |
|---|---------|-------------|-------|------|
| 01 | **Racing 3–1 Peñarol** | Copa Libertadores 2025 — Octavos (vuelta) | 2025 | [Ver página](https://sanzlucas72-creator.github.io/racing-data-lab) |

---

## Stack tecnológico

- **Python 3.10+** — análisis y visualización
- `pandas` — manipulación de datos
- `matplotlib` / `numpy` — gráficos estáticos
- **Chart.js** — gráficos interactivos en web
- **GitHub Pages** — publicación de páginas HTML

---

## Estructura del repo

```
racing-data-lab/
├── index.html          # Dashboard interactivo (GitHub Pages)
├── analysis.py         # Script Python completo
├── analysis.ipynb      # Notebook Jupyter
├── README.md
└── assets/
    └── racing_vs_peñarol.png   # Gráfico exportado
```

---

## Cómo ejecutar el análisis

```bash
# 1. Clonar el repo
git clone https://github.com/sanzlucas72-creator/racing-data-lab.git
cd racing-data-lab

# 2. Instalar dependencias
pip install pandas matplotlib numpy

# 3. Ejecutar el script
python analysis.py

# O abrir el notebook
jupyter notebook analysis.ipynb
```

---

## Métricas del análisis — Racing 3–1 Peñarol

| Métrica | Racing | Peñarol |
|---------|--------|---------|
| Posesión (%) | **68.1** | 31.9 |
| Tiros totales | **26** | 16 |
| Tiros a gol | **7** | 6 |
| Precisión tiros (%) | 26.9 | **37.5** |
| Eficiencia goleadora (%) | **42.9** | 16.7 |
| Tiros por % posesión | 0.38 | **0.50** |
| Córners | **9** | 7 |
| Tarjetas amarillas | 3 | 4 |

> **Lectura clave:** Peñarol fue más preciso en sus tiros (37.5% vs 26.9%) pero Racing fue 2.5x más eficiente convirtiendo chances en goles (42.9% vs 16.7%). El resultado refleja eficiencia, no solo dominio territorial.

---

## Fuente de datos

ESPN Deportes — Copa Libertadores 2025

---

*Racing Club Data Lab — Buenos Aires, Argentina*
