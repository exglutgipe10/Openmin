import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

players_list = ["Chilli Beans", "Carol Óticas", "Ótica América", "Óticas Brasil", "Warby Parker (US)"]
categories = ["Site UX", "E-commerce", "Instagram", "WhatsApp", "Automacao", "AR Try-on", "CRM/Follow-up", "Precos Visiveis"]
scores = {
    "Chilli Beans":      [9, 9, 9, 7, 5, 0, 2, 9],
    "Carol Óticas":      [0, 0, 0, 0, 0, 0, 0, 0],
    "Ótica América":     [6, 5, 4, 8, 3, 0, 2, 0],
    "Óticas Brasil":     [7, 7, 0, 8, 4, 0, 2, 9],
    "Warby Parker (US)": [9, 9, 9, 8, 9, 10, 9, 9],
}
colors = ["#FF6B35", "#9B9B9B", "#2E86AB", "#A23B72", "#4CAF50"]

fig, axes = plt.subplots(1, 2, figsize=(18, 8))
fig.patch.set_facecolor("#0D1117")
ax1 = axes[0]
x = np.arange(len(categories))
width = 0.15
for i, (player, sc) in enumerate(scores.items()):
    ax1.bar(x + i * width, sc, width, label=player, color=colors[i], alpha=0.85, edgecolor='none')
ax1.set_xlabel("Categorias", fontsize=11, color="white")
ax1.set_ylabel("Pontuacao (0-10)", fontsize=11, color="white")
ax1.set_title("Comparativo de Presenca Digital — Oicas Brasil", fontsize=14, color="white", fontweight="bold", pad=15)
ax1.set_xticks(x + width * 2)
ax1.set_xticklabels(categories, rotation=30, ha="right", fontsize=9, color="#AAAAAA")
ax1.tick_params(colors="white")
for spine in ["bottom", "left"]:
    ax1.spines[spine].set_color("#333")
for spine in ["top", "right"]:
    ax1.spines[spine].set_color("none")
ax1.set_facecolor("#161B22")
ax1.set_ylim(0, 11)
ax1.yaxis.set_tick_params(labelcolor="white")
ax1.legend(fontsize=8, loc="upper right", framealpha=0.3, labelcolor="white")
ax1.grid(axis="y", color="#333333", linewidth=0.5)

ax2 = axes[1]
ax2.set_facecolor("#161B22")
matrix = np.array([scores[p] for p in players_list], dtype=float)
im = ax2.imshow(matrix, cmap="RdYlGn", aspect="auto", vmin=0, vmax=10)
ax2.set_xticks(np.arange(len(categories)))
ax2.set_yticks(np.arange(len(players_list)))
ax2.set_xticklabels(categories, rotation=35, ha="right", fontsize=9, color="#AAAAAA")
ax2.set_yticklabels(players_list, fontsize=10, color="white")
ax2.set_title("Mapa de Calor — Niveis de Presenca Digital", fontsize=14, color="white", fontweight="bold", pad=15)
for i in range(len(players_list)):
    for j in range(len(categories)):
        val = matrix[i, j]
        ax2.text(j, i, str(int(val)), ha="center", va="center", color="white" if val < 5 else "black", fontsize=10, fontweight="bold")
plt.colorbar(im, ax=ax2, label="Pontuacao 0-10", shrink=0.8)
plt.tight_layout()
plt.savefig("figures/oticas_comparativo_digital.png", dpi=150, bbox_inches="tight", facecolor="#0D1117")
plt.close()
print("Figure 1 saved.")

fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.patch.set_facecolor("#0D1117")
ax1 = axes[0]
ax1.set_facecolor("#161B22")
gaps = ["AR/VR Try-on", "CRM + Follow-up", "Automacao WhatsApp", "Conteudo Educacional", "Precos Transparentes", "Social Media Ativo"]
gap_scores = [95, 80, 65, 70, 40, 50]
bar_colors = ["#FF6B35" if s >= 60 else "#FFA500" if s >= 40 else "#4CAF50" for s in gap_scores]
bars = ax1.barh(gaps[::-1], gap_scores[::-1], color=bar_colors[::-1], alpha=0.85, edgecolor="none")
ax1.set_xlabel("% do Mercado que NAO faz bem", fontsize=11, color="white")
ax1.set_title("GAPS do Mercado Brasileiro de Oicas", fontsize=13, color="white", fontweight="bold", pad=10)
ax1.tick_params(colors="white")
for spine in ["bottom", "left"]:
    ax1.spines[spine].set_color("#333")
for spine in ["top", "right"]:
    ax1.spines[spine].set_color("none")
ax1.set_xlim(0, 100)
for bar, val in zip(bars, gap_scores[::-1]):
    ax1.text(val + 1, bar.get_y() + bar.get_height() / 2, str(val) + "%", va="center", color="white", fontsize=10)

ax2 = axes[1]
ax2.set_facecolor("#161B22")
ops = ["WhatsApp Automation", "CRM de Retencao", "Conteudo Local Geo-targeting", "AR Try-on (barato)", "Reviews 5 estrelas Google", "Programa de Fidelidade digital"]
opp_scores = [9, 8, 9, 7, 8, 7]
opp_colors = ["#4CAF50" if s >= 8 else "#8BC34A" for s in opp_scores]
bars2 = ax2.barh(ops[::-1], opp_scores[::-1], color=opp_colors[::-1], alpha=0.85, edgecolor="none")
ax2.set_xlabel("Oportunidade (0-10)", fontsize=11, color="white")
ax2.set_title("OPORTUNIDADES para Pequenas Oicas", fontsize=13, color="white", fontweight="bold", pad=10)
ax2.tick_params(colors="white")
for spine in ["bottom", "left"]:
    ax2.spines[spine].set_color("#333")
for spine in ["top", "right"]:
    ax2.spines[spine].set_color("none")
ax2.set_xlim(0, 10)
for bar, val in zip(bars2, opp_scores[::-1]):
    ax2.text(val + 0.1, bar.get_y() + bar.get_height() / 2, str(val), va="center", color="white", fontsize=10)
plt.tight_layout()
plt.savefig("figures/oticas_gaps_oportunidades.png", dpi=150, bbox_inches="tight", facecolor="#0D1117")
plt.close()
print("Figure 2 saved.")

fig, ax = plt.subplots(figsize=(12, 9))
fig.patch.set_facecolor("#0D1117")
ax.set_facecolor("#161B22")
positioning = {
    "Chilli Beans":       (7.5, 6.0),
    "Carol Óticas":       (3.0, 2.0),
    "Ótica América":      (5.0, 7.5),
    "Óticas Brasil":      (5.5, 4.0),
    "Warby Parker (US)":  (9.0, 9.0),
    "Pequena Otica Local":(2.5, 5.5),
}
size_map = {"Chilli Beans": 800, "Carol Óticas": 200, "Ótica América": 200, "Óticas Brasil": 200, "Warby Parker (US)": 900, "Pequena Otica Local": 400}
color_map = {"Chilli Beans": "#FF6B35", "Carol Óticas": "#9B9B9B", "Ótica América": "#2E86AB", "Óticas Brasil": "#A23B72", "Warby Parker (US)": "#4CAF50", "Pequena Otica Local": "#FFD700"}
for player, (x, y) in positioning.items():
    ax.scatter(x, y, s=size_map[player], c=color_map[player], alpha=0.7, edgecolors="white", linewidth=1.5, zorder=3)
    ax.annotate(player, (x, y), xytext=(8, 8), textcoords="offset points", fontsize=10, color="white", fontweight="bold", zorder=4)
ax.axhline(y=5, color="#333", linestyle="--", linewidth=0.8, zorder=1)
ax.axvline(x=5, color="#333", linestyle="--", linewidth=0.8, zorder=1)
ax.set_xlabel("Presenca Digital (tecnologia + social) >", fontsize=12, color="white")
ax.set_ylabel("Experiencia do Cliente (UX + follow-up) >", fontsize=12, color="white")
ax.set_title("Mapa de Posicionamento Competitivo", fontsize=14, color="white", fontweight="bold", pad=15)
ax.set_xlim(0, 11)
ax.set_ylim(0, 11)
ax.tick_params(colors="white")
for spine in ["bottom", "left"]:
    ax.spines[spine].set_color("#333")
for spine in ["top", "right"]:
    ax.spines[spine].set_color("none")
ax.text(7.5, 9.5, "LIDERES DIGITAIS", fontsize=9, color="#4CAF50", ha="center", alpha=0.8)
ax.text(2.5, 9.5, "TRADICIONAL", fontsize=9, color="#2E86AB", ha="center", alpha=0.8)
ax.text(7.5, 1.5, "COMERCIAL DIGITAL", fontsize=9, color="#FF6B35", ha="center", alpha=0.8)
ax.text(2.5, 1.5, "INVISIVEIS ONLINE", fontsize=9, color="#9B9B9B", ha="center", alpha=0.8)
ax.text(4.0, 5.5, "ZONA DE OPORTUNIDADE", fontsize=9, color="#FFD700", ha="center", alpha=0.8)
plt.tight_layout()
plt.savefig("figures/oticas_posicionamento.png", dpi=150, bbox_inches="tight", facecolor="#0D1117")
plt.close()
print("Figure 3 saved.")
print("All figures generated.")
