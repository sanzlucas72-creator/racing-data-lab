"""
Racing Club Data Lab
====================
Análisis estadístico: Racing 3-1 Peñarol
Copa Libertadores 2025 — Octavos de final (vuelta)

Autor : Lucas Sanz
GitHub: https://github.com/sanzlucas72-creator
LinkedIn: https://www.linkedin.com/in/lucas-matias-sanz-b0960a279/
Fuente: ESPN Deportes
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# ── Paleta ────────────────────────────────────────────────────────────────────
C_RACING  = "#1a4b8c"
C_PEÑAROL = "#b88a00"

# ── 1. Datos base ─────────────────────────────────────────────────────────────
stats = {
    "Posesión (%)":       {"Racing": 68.1, "Peñarol": 31.9},
    "Tiros totales":      {"Racing": 26,   "Peñarol": 16},
    "Tiros a gol":        {"Racing": 7,    "Peñarol": 6},
    "Córners":            {"Racing": 9,    "Peñarol": 7},
    "Tarjetas amarillas": {"Racing": 3,    "Peñarol": 4},
    "Atajadas":           {"Racing": 5,    "Peñarol": 4},
}

goles = {"Racing": 3, "Peñarol": 1}

df = pd.DataFrame(stats).T
print("=" * 55)
print("  ESTADÍSTICAS BASE — RACING 3-1 PEÑAROL")
print("  Copa Libertadores 2025 — Octavos · Vuelta")
print("=" * 55)
print(df.to_string())

# ── 2. Métricas derivadas ─────────────────────────────────────────────────────
def metricas_derivadas(df, goles):
    """Calcula precisión, eficiencia goleadora y ratio tiros/posesión."""
    resultados = {}
    for equipo in ["Racing", "Peñarol"]:
        tiros_tot = df.loc["Tiros totales", equipo]
        tiros_gol = df.loc["Tiros a gol", equipo]
        posesion  = df.loc["Posesión (%)", equipo]

        resultados[equipo] = {
            "Precisión tiros (%)":        round(tiros_gol / tiros_tot * 100, 1),
            "Eficiencia goleadora (%)":   round(goles[equipo] / tiros_gol * 100, 1),
            "Tiros por % posesión":       round(tiros_tot / posesion, 2),
        }
    return pd.DataFrame(resultados)

df_derivadas = metricas_derivadas(df, goles)

print("\n" + "=" * 55)
print("  MÉTRICAS DERIVADAS")
print("=" * 55)
print(df_derivadas.to_string())

# ── 3. DataFrame completo ─────────────────────────────────────────────────────
df_completo = pd.concat([df, df_derivadas.T])
print("\n" + "=" * 55)
print("  ANÁLISIS COMPLETO")
print("=" * 55)
print(df_completo.round(2).to_string())

# ── 4. Visualización — 4 subplots ─────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle(
    "Racing 3 – 1 Peñarol · Copa Libertadores 2025",
    fontsize=14, fontweight="bold", y=1.01
)

# 4a. Barras horizontales — estadísticas base
ax1 = axes[0, 0]
metricas_base = ["Tiros totales", "Tiros a gol", "Córners", "Atajadas", "Tarjetas amarillas"]
y = np.arange(len(metricas_base))
w = 0.35
ax1.barh(y + w/2, [df.loc[m, "Racing"]  for m in metricas_base], w, color=C_RACING,  label="Racing")
ax1.barh(y - w/2, [df.loc[m, "Peñarol"] for m in metricas_base], w, color=C_PEÑAROL, label="Peñarol")
ax1.set_yticks(y)
ax1.set_yticklabels(metricas_base, fontsize=9)
ax1.set_title("Estadísticas generales", fontsize=10)
ax1.legend(fontsize=8)
ax1.set_xlabel("Cantidad")
ax1.spines[["top", "right"]].set_visible(False)

# 4b. Dona — posesión
ax2 = axes[0, 1]
ax2.pie(
    [68.1, 31.9],
    labels=["Racing 68.1%", "Peñarol 31.9%"],
    colors=[C_RACING, C_PEÑAROL],
    startangle=90,
    wedgeprops=dict(width=0.5),
    autopct="%1.1f%%",
    pctdistance=0.75,
    textprops={"fontsize": 9},
)
ax2.set_title("Posesión del balón", fontsize=10)

# 4c. Barras agrupadas — calidad ofensiva
ax3 = axes[1, 0]
cats = ["Precisión\ntiros (%)", "Eficiencia\ngoleadora (%)"]
vr = [df_derivadas.loc["Precisión tiros (%)",      "Racing"],
      df_derivadas.loc["Eficiencia goleadora (%)", "Racing"]]
vp = [df_derivadas.loc["Precisión tiros (%)",      "Peñarol"],
      df_derivadas.loc["Eficiencia goleadora (%)", "Peñarol"]]
x = np.arange(len(cats))
ax3.bar(x - 0.2, vr, 0.35, color=C_RACING,  label="Racing")
ax3.bar(x + 0.2, vp, 0.35, color=C_PEÑAROL, label="Peñarol")
for i, (a, b) in enumerate(zip(vr, vp)):
    ax3.text(i - 0.2, a + 0.5, f"{a:.1f}%", ha="center", fontsize=8)
    ax3.text(i + 0.2, b + 0.5, f"{b:.1f}%", ha="center", fontsize=8)
ax3.set_xticks(x)
ax3.set_xticklabels(cats, fontsize=9)
ax3.set_title("Calidad ofensiva", fontsize=10)
ax3.set_ylabel("%")
ax3.legend(fontsize=8)
ax3.spines[["top", "right"]].set_visible(False)

# 4d. Radar — perfil comparativo
ax4 = axes[1, 1]
ax4.remove()
ax4 = fig.add_subplot(2, 2, 4, polar=True)
cats_radar = ["Posesión\n(/10)", "Tiros\ntotales", "Tiros\na gol", "Córners", "Atajadas"]
vals_r = [68.1/10, 26/3, 7.0, 9*10/12, 5*10/8]
vals_p = [31.9/10, 16/3, 6.0, 7*10/12, 4*10/8]
N      = len(cats_radar)
angles = np.linspace(0, 2*np.pi, N, endpoint=False).tolist()
vals_r_plot = vals_r + vals_r[:1]
vals_p_plot = vals_p + vals_p[:1]
angles_plot = angles + angles[:1]
ax4.plot(angles_plot, vals_r_plot, color=C_RACING,  linewidth=2)
ax4.fill(angles_plot, vals_r_plot, color=C_RACING,  alpha=0.2)
ax4.plot(angles_plot, vals_p_plot, color=C_PEÑAROL, linewidth=2)
ax4.fill(angles_plot, vals_p_plot, color=C_PEÑAROL, alpha=0.2)
ax4.set_thetagrids(np.degrees(angles), cats_radar, fontsize=8)
ax4.set_title("Perfil comparativo (radar)", fontsize=10, pad=15)
ax4.legend(
    handles=[
        mpatches.Patch(color=C_RACING,  label="Racing"),
        mpatches.Patch(color=C_PEÑAROL, label="Peñarol"),
    ],
    loc="upper right", bbox_to_anchor=(1.3, 1.1), fontsize=8
)

plt.tight_layout()
plt.savefig("racing_vs_peñarol.png", dpi=150, bbox_inches="tight")
print("\nGráfico guardado: racing_vs_peñarol.png")
plt.show()
