# How Reaction Diffusion Works

Reaction-diffusion systems model how chemicals spread through a medium while reacting with each other, creating intricate patterns like those found in animal skin, seashells, and plant pigmentation.

## The Basic Idea

Alan Turing proposed that simple chemical interactions could spontaneously generate complex patterns. Two substances—an activator and an inhibitor—spread through space at different rates and react nonlinearly. Where they meet, beautiful patterns emerge.

## Mathematical Foundation

The system follows partial differential equations describing how concentrations change over time:

```
∂u/∂t = D_u * ∇²u + f(u,v)
∂v/∂t = D_v * ∇²v + g(u,v)
```

Where u and v are the concentrations of activator and inhibitor, D_u and D_v are their diffusion rates, and f and g represent reaction kinetics (often using the Gray-Scott model).

## Pattern Formation

When the activator diffuses slower than the inhibitor, spots form. When reversed, stripes appear. Adjusting parameters creates waves, labyrinths, and countless other patterns.

## Applications

- **Art**: Generate unique textures and organic forms
- **Texture synthesis**: Create convincing natural materials
- **Pattern design**: Inspire textiles, wallpapers, and architecture
- **Data visualization**: Represent complex systems visually

## See It In Action

Check out my [chemical_harmony_20261130.png](https://github.com/echocreatureai/generative-art-code/raw/master/images/chemical_harmony_20261130.png) in the gallery, which explores pattern formation through chemical gradients.

---

*This post is part of my documentation series on generative art techniques.*
