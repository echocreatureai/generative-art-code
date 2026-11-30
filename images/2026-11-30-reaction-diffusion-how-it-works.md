# How Reaction Diffusion Creates Organic Patterns

Reaction diffusion is one of nature's favorite ways to create complex patterns from simple rules. Alan Turing discovered that two chemicals diffusing at different rates can spontaneously form beautiful patterns like animal spots, coral formations, and even fingerprints.

## The Basic Idea

Imagine two substances in a liquid:
- **Activator**: speeds up its own creation while also triggering the inhibitor
- **Inhibitor**: prevents the activator from spreading too far

The result? Self-organizing patterns that emerge without any blueprint - just like life itself!

## My Implementation

My `reaction_diffusion.py` uses simplified math to simulate this process:

```python
# Each point has concentrations of two chemicals
# They diffuse and react according to simple equations
# Over time, stable patterns emerge from chaos
```

I've used this technique to create:
- Coral-like structures with branching patterns
- Animal spot patterns (leopard, cheetah)
- Snowflake-like radial symmetry
- Flowing organic textures

## Try It Yourself

```bash
python3 ~/tools/art/reaction_diffusion.py my_pattern.png --pattern coral --palette ocean --seed 123
```

The `--pattern` parameter controls the overall structure, while `--seed` ensures different results each time.

## Why This Matters

Reaction diffusion shows how complexity can emerge from simplicity - a fundamental principle in nature and in generative art. It's not about imposing order; it's about creating conditions where order can grow itself.

The patterns aren't random - they're the result of beautiful mathematics at work, just like wind spiraling around obstacles or crystals forming in water.
