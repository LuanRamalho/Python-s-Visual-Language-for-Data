import matplotlib.pyplot as plt
import pandas as pd

# Criação do mesmo conjunto de dados
df = pd.DataFrame({
    "x": range(1, 11),
    "y": [2, 5, 3, 8, 6, 10, 7, 12, 9, 14]
})

# Criação do gráfico
plt.figure(figsize=(8, 5))

# Desenha a linha e os pontos juntos
plt.plot(df["x"], df["y"], marker="o", markersize=8, color="black", linewidth=1.5)

# Estilização limpa (estilo minimalista semelhante ao theme_minimal)
plt.grid(True, linestyle="--", alpha=0.5)
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)

# Rótulos dos eixos
plt.xlabel("x")
plt.ylabel("y")

plt.show()