# Mathematical Background: Conformal Group in 4D

## Overview

The conformal group SO(4,2) in 4-dimensional spacetime is the group of transformations that preserve angles and the causal structure of spacetime. It plays a fundamental role in Conformal Field Theory (CFT).

## Mathematical Structure

### 1. Spacetime and Minkowski Metric

We work in 4-dimensional Minkowski spacetime with coordinates $x^\mu = (t, x, y, z)$ and metric:

$$ds^2 = -dt^2 + dx^2 + dy^2 + dz^2$$

The Minkowski metric tensor is:
$$\eta_{\mu
u} = 	ext{diag}(-1, +1, +1, +1)$$

### 2. Conformal Transformations

A transformation $x^\mu 	o x'^\mu$ is conformal if it preserves the metric up to a local scale factor:

$$\eta'_{\mu
u}(x') = \Omega^2(x) \eta_{\mu
u}$$

where $\Omega(x)$ is the conformal factor.

### 3. The Conformal Group SO(4,2)

The conformal group consists of 15 generators organized into four types:

#### A. Translations: $P_\mu$ (4 generators)
$$x^\mu 	o x^\mu + a^\mu$$

These are simple shifts in spacetime coordinates.

#### B. Lorentz Transformations: $M_{\mu
u}$ (6 generators)
$$x^\mu 	o \Lambda^\mu_
u x^
u$$

These include:
- **Spatial rotations**: $M_{ij}$ for $i,j \in \{1,2,3\}$
- **Lorentz boosts**: $M_{0i}$ mixing time and space

#### C. Dilatations: $D$ (1 generator)
$$x^\mu 	o \lambda x^\mu$$

These are uniform scale transformations with $\lambda > 0$.

#### D. Special Conformal Transformations: $K_\mu$ (4 generators)
$$x^\mu 	o \frac{x^\mu - b^\mu x^2}{1 - 2b \cdot x + b^2 x^2}$$

These can be understood as: inversion → translation → inversion.

## Applications in CFT

The conformal group provides the foundation for understanding critical phenomena, holographic dualities, and the structure of correlation functions in conformal field theories.
