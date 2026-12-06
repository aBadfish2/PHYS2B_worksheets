import matplotlib.pyplot as plt
from matplotlib.patches import Circle

# --- Settings ---------------------------------------------------------------
sign = "+"           # use "-" for two negative charges (still repel)
color = "#d62728" if sign == "+" else "#1f77b4"
x1, x2 = -2.0, 2.0   # charge positions (y = 0)
radius = 0.45
arrow_len = 1.6      # equal length for both: Newton's third law

# --- Figure -----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7, 3))
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-5, 5)
ax.set_ylim(-1.8, 1.8)

# Charges
for x, name in [(x1, "$q_1$"), (x2, "$q_2$")]:
    ax.add_patch(Circle((x, 0), radius, color=color, zorder=3))
    ax.text(x, 0, sign, color="white", ha="center", va="center",
            fontsize=18, fontweight="bold", zorder=4)
    ax.text(x, -0.9, name, ha="center", va="center", fontsize=14)

# Force arrows, pointing away from each other
arrow_style = dict(arrowstyle="-|>", mutation_scale=20, lw=2.5, color="black")
ax.annotate("", xy=(x1 - radius - arrow_len, 0), xytext=(x1 - radius, 0),
            arrowprops=arrow_style)
ax.annotate("", xy=(x2 + radius + arrow_len, 0), xytext=(x2 + radius, 0),
            arrowprops=arrow_style)

# Force labels
ax.text(x1 - radius - arrow_len / 2, 0.35, r"$\vec{F}_{21}$",
        ha="center", fontsize=14)
ax.text(x2 + radius + arrow_len / 2, 0.35, r"$\vec{F}_{12}$",
        ha="center", fontsize=14)

# Distance marker between the charges
ax.annotate("", xy=(x1, 1.0), xytext=(x2, 1.0),
            arrowprops=dict(arrowstyle="<->", lw=1.2, color="gray"))
ax.text(0, 1.2, "$r$", ha="center", fontsize=14, color="gray")

plt.tight_layout()
plt.savefig("repelling_charges.png", dpi=300, bbox_inches="tight")
plt.savefig("repelling_charges.pdf", bbox_inches="tight")  # vector, for LaTeX
plt.show()
