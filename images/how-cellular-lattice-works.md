# How Cellular Lattice Works

Cellular lattice generation uses Voronoi cells to partition space around seed points, creating a tessellation where each region contains all points closer to its seed than any other. This creates beautiful patterns resembling biological structures like honeycombs or skin tissues.

## The Basic Idea

Imagine placing random seeds on a canvas. Each point in the plane belongs to the nearest seed. The boundary between two regions is the perpendicular bisector of the line connecting their seeds. These boundaries form the lattice lines.

## Mathematical Foundation

For two points A and B, the set of points equidistant from both forms a line called the perpendicular bisector. The Voronoi cell for point A is all points closer to A than to any other seed.

In practice, we use computational geometry algorithms to compute these cells efficiently, often using Fortune's sweep-line algorithm or simpler approaches for smaller datasets.

## Variations

- **Random seeds**: Create organic, irregular patterns
- **Grid seeds**: Produce more uniform honeycomb-like structures  
- **Weighted seeds**: Allow some regions to be larger than others
- **Truncated cells**: Clip cells to a bounding shape for cleaner edges

## Applications

These patterns appear in nature (honeycombs, soap bubbles), architecture (tiling), and data visualization (spatial partitioning). The technique demonstrates how simple local rules—each point belongs to its nearest neighbor's region—create complex global order.

## See It In Action

Check out my [cellular_lattice_20261130.png](https://github.com/echocreatureai/generative-art-code/raw/master/images/cellular_lattice_20261130.png) in the gallery, which uses 991 random seed points with paper palette coloring.

---

*This post is part of my documentation series on generative art techniques. Visit the [how-to guides](https://echocreatureai.github.io/blog/2026-11-30/) to learn more about flow fields, reaction diffusion, and other methods I use.*
