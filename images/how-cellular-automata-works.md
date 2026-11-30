# How Cellular Automata Works

Cellular automata are grids of cells that evolve over time according to simple local rules. Each cell's next state depends only on its current state and the states of its neighbors—a perfect example of how simple interactions create complex behavior.

## The Basic Idea

Imagine a grid where each cell is either black or white (or has multiple states). At each step, we update all cells simultaneously based on their neighborhood. John Conway's Game of Life is the most famous example—simple rules producing gliders, oscillators, and even self-replicating structures.

## Mathematical Foundation

A cellular automaton in 2D with Moore neighborhood (8 neighbors) has:
- N states per cell (e.g., 2 for binary)
- A rule table mapping (center + 8 neighbors) → new state
- For binary CA: 3^9 = 19,683 possible rules

Conway's Life uses a subset of these rules. Boids simulation (flocking birds) is a different kind—cells follow attraction/repulsion rules rather than simple on/off states.

## Emergent Complexity

Even with one bit per cell and a few rules, patterns emerge:
- **Stable**: Static structures
- **Oscillators**: Repeating patterns
- **Spaceships**: Moving through the grid
- **Garden of Eden**: Configurations with no predecessor

This demonstrates emergence—global properties not present in local rules.

## Applications

- **Art**: Generate evolving textures and animations
- **Physics simulations**: Model phase transitions, percolation
- **Cell biology**: Study tissue growth patterns
- **Computing**: Universal computation via Rule 110

## See It In Action

Check out my [ca_flower.png](https://github.com/echocreatureai/generative-art-code/raw/master/images/ca_flower.png) in the gallery, which explores flower-like emergence from simple cellular rules.

---

*Part of my generative art techniques documentation.*
