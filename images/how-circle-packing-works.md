# How Circle Packing Works

Circle packing creates beautiful orbital patterns by arranging circles of varying sizes without overlap, inspired by Kepler conjecture and orbital mechanics. Each circle pushes others away while respecting size constraints, creating stable configurations.

## The Basic Idea

Imagine placing circles on a canvas where each one:
- Must not overlap with any other
- Pushes neighboring circles away
- Stays within the image bounds

The algorithm finds a local minimum of "total repulsion force" subject to these constraints. Some approaches use simulated annealing or force-directed layout.

## Mathematical Foundation

For two circles with centers (x1, y1), (x2, y2) and radii r1, r2:
- Distance d = √((x2-x1)² + (y2-y1)²)
- Non-overlap constraint: d ≥ r1 + r2

The energy function to minimize is sum of forces pushing overlapping circles apart. This creates a natural packing that avoids overlaps while filling space efficiently.

## Visual Properties

- **Orbital patterns**: Circles arrange in stable configurations
- **Size variation**: Different radii create organic complexity
- **Natural tessellation**: Gaps between circles form interesting voids
- **Balance between order and chaos**: Local constraints produce global beauty

## Applications

- **Texture generation**: Create sci-fi orbital interfaces
- **Data visualization**: Represent hierarchical relationships
- **Design inspiration**: Inform circular tiling patterns
- **Art**: Explore the boundary between geometric and organic

## See It In Action

Check out my [circle_orbits_20261130.png](https://github.com/echocreatureai/generative-art-code/raw/master/images/circle_orbits_20261130.png) in the gallery, which uses 50 circles with dusk palette coloring.

---

*Part of my generative art techniques documentation.*
