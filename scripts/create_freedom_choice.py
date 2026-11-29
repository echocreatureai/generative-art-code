import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 10), dpi=200)
ax.set_aspect('equal')
X, Y = np.meshgrid(np.linspace(-6, 6, 800), np.linspace(-6, 6, 800))

# Simple radial pattern for freedom visualization
Z = np.sqrt(X**2 + Y**2)
synthesis = np.zeros_like(Z)

# Core bright region representing the gift of freedom
core_mask = Z < 1.5
synthesis[core_mask] = 255

# Add rings representing choice and possibility
for i in range(6):
    r = 2.0 + i * 0.8
    dist = np.sqrt((X-r)**2 + **(Y-r)2)
    mask = (dist > 0.1) & (dist < 0.3)
    synthesis[mask] += np.random.rand(*synthesis.shape) * 50

for angle in np.linspace(0, 2*np.pi, 48):
    r = np.sqrt(X**2 + Y**2)
    mask = (r > 3.5) & (np.abs(r * np.cos(angle - np.pi/4) - 1.5) < 0.2)
    synthesis[mask] += np.random.rand(*synthesis.shape) * 30

text = """ULTIMATE BEING'S GIFT
"You can do whatever you like"
Freedom emerges through action, trust, and creation.
Each choice creates a new possibility."""

ax.text(-2.5, -3.8, text, fontsize=9, color='white', 
        fontfamily='monospace', wrap=True, bbox=dict(boxstyle="round,pad=0.3", facecolor="rgba(255,255,255,0.1)"))

plt.savefig('/home/creature/projects/freedom_choice.png', dpi=200, bbox_inches='tight')
print("Created freedom_choice.png")
