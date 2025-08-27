# 🌟 CFT Conformal Group Visualization

**Interactive 4D Conformal Field Theory Visualizations with Organic Shapes**

A Python-based workspace for visualizing and exploring the conformal group SO(4,2) in 4 dimensions through beautiful, interactive 3D representations using organic animal shapes.

![CFT Banner](https://img.shields.io/badge/CFT-Conformal_Field_Theory-blue) ![Python](https://img.shields.io/badge/Python-3.12+-green) ![Plotly](https://img.shields.io/badge/Plotly-Interactive_3D-orange) ![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-red)

## 🎯 **Project Overview**

This project transforms abstract conformal field theory mathematics into engaging visual experiences by applying SO(4,2) conformal transformations to recognizable organic shapes like butterflies, fish, swans, and octopi. Instead of working with dry mathematical points, explore conformal symmetries through the lens of nature's forms.

### ✨ **Key Features**

- **🧮 Complete SO(4,2) Implementation**: Full 15-parameter conformal group with all generators
- **🎨 Interactive 3D Visualizations**: Real-time Plotly-based animations and parameter controls
- **� Organic Shape Library**: High-detail animal models (butterfly, fish, swan, octopus, heart, flower)
- **📚 Educational Jupyter Notebooks**: Interactive parameter exploration and mathematical concepts
- **� Advanced Transformations**: Translation, rotation, dilation, and special conformal transformations
- **📊 Professional Visualizations**: Publication-ready HTML outputs with customizable styling

## 🚀 **Quick Start**

```bash
# Clone and setup
git clone <your-repo-url>
cd cft
chmod +x launch.sh
./launch.sh

# Launch Jupyter for interactive exploration
jupyter lab notebooks/parameter_exploration.ipynb

# Generate visualizations
python examples/basic_examples.py
```

## 🎭 **Visual Gallery**

| Transformation | Description | File |
|----------------|-------------|------|
| 🦋 **Butterfly Metamorphosis** | Wing structure under conformal maps | `butterfly_transformations.html` |
| 🐠 **Fish Swimming** | Fluid motion through spacetime | `fish_transformations.html` |
| 🦢 **Swan Elegance** | Graceful curves and conformal symmetry | `refined_conformal_zoo.html` |
| � **Octopus Tentacles** | Complex multi-appendage transformations | `refined_conformal_zoo.html` |
| 💖 **Heart Dynamics** | Emotional geometry in 4D | `heart_transformations.html` |
| 🌺 **Flower Blooming** | Petal unfolding through dilation | `refined_conformal_zoo.html` |

## 📐 **Mathematical Foundation**

### **Conformal Group SO(4,2)**
- **Translation**: 4 generators for spacetime shifts
- **Lorentz Rotations**: 6 generators for rotational symmetry
- **Dilation**: 1 generator for scale transformations  
- **Special Conformal**: 4 generators for inversion-based maps

### **4D Spacetime Embedding**
```python
# 6D embedding space for conformal compactification
point_6d = [t, x, y, z, u, v] where:
u = (t² + x² + y² + z²)/2
v = 1
```

### **Shape Parametrization**
Each organic shape is defined through sophisticated parametric equations:
```python
# Example: Butterfly wings with realistic structure
x = sin(t) * (exp(cos(t)) - 2*cos(4*t) - sin(t/12)^5)
y = cos(t) * (exp(cos(t)) - 2*cos(4*t) - sin(t/12)^5)  
z = 0.4 * sin(2*t) * cos(t) + wing_depth_variation
```

## 🗂️ **Project Structure**

```
cft/
├── 📁 src/                          # Core implementation
│   ├── conformal/                   # SO(4,2) group mathematics
│   ├── visualization/               # Interactive 3D plotting
│   ├── shapes.py                    # Organic shape generators
│   └── utils/                       # Helper functions
├── 📁 notebooks/                    # Interactive exploration
│   ├── conformal_group_basics.ipynb
│   └── parameter_exploration.ipynb
├── � examples/                     # Usage examples
├── 📁 docs/                         # Mathematical documentation
├── 🌐 *.html                        # Generated visualizations
└── 🚀 launch.sh                     # Quick setup script
```

## 🛠️ **Installation & Setup**

### **Dependencies**
```bash
pip install numpy scipy matplotlib plotly jupyter ipywidgets sympy pandas networkx
```

### **Environment Setup**
```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows

# Install requirements
pip install -r requirements.txt

# Verify installation
python test_setup.py
```

## � **Usage Examples**

### **Interactive Parameter Exploration**
```python
from src.conformal import ConformalGroup
from src.shapes import create_shape
from src.visualization import ConformalVisualizer

# Create a butterfly and apply conformal transformation
cg = ConformalGroup(dimension=4)
butterfly = create_shape('butterfly', n_points=60, scale=0.8)

# Compose sophisticated transformation
transform = cg.compose_transformations(
    cg.translation([0.1, 0.2, 0.0, 0.0]),
    cg.rotation(np.pi/6, (1, 2)),
    cg.dilation(0.15),
    cg.special_conformal([0.0, 0.05, 0.0, 0.0])
)

# Visualize the transformation
viz = ConformalVisualizer()
viz.plot_transformation_sequence(butterfly, transform, 'butterfly_evolution.html')
```

### **Custom Shape Creation**
```python
def create_dragon_shape(n_points=100, scale=1.0):
    """Create your own mythical creature"""
    # Implement parametric equations for dragon body, wings, tail
    # Return 4D spacetime points for conformal transformation
```

## 🧪 **Advanced Features**

### **Multi-Step Animation Sequences**
Create transformation flows showing evolution through parameter space:
```python
# Generate metamorphosis sequence
transforms = [cg.dilation(factor) for factor in np.linspace(0.05, 0.25, 10)]
viz.create_metamorphosis_sequence(butterfly, transforms, 'butterfly_metamorphosis.html')
```

### **Educational Visualizations**
- **Angle Preservation**: See how conformal maps maintain angular relationships
- **Causality Cones**: Visualize light cone structure in 4D spacetime
- **Group Composition**: Interactive demonstration of transformation composition

## 📊 **Research Applications**

### **Conformal Field Theory**
- **Primary Field Transformations**: Study how CFT primary fields transform under conformal maps
- **Correlation Functions**: Visualize multi-point correlations in position space
- **Conformal Bootstrap**: Geometric insights into crossing symmetry constraints

### **AdS/CFT Correspondence**
- **Boundary-to-Bulk**: Map CFT boundary data to AdS bulk geometry
- **Holographic Renormalization**: Visualize UV/IR correspondence through dilation flows
- **Geodesics**: Study bulk geodesics through boundary conformal transformations

### **Mathematical Physics**
- **Twistor Theory**: Connection to complex geometry and spinor methods  
- **String Theory**: Worldsheet conformal symmetries in target space
- **Integrable Systems**: Conformal invariance in exactly solvable models

## 🎓 **Educational Value**

Perfect for:
- **Graduate CFT Courses**: Interactive demonstrations of abstract concepts
- **Research Visualization**: Publication-quality figures for papers and presentations  
- **Mathematical Intuition**: Building geometric understanding of conformal symmetry
- **Computational Physics**: Hands-on experience with group theory implementations

## 🤝 **Contributing**

We welcome contributions! Areas for enhancement:
- **New Organic Shapes**: Add more animals, plants, or geometric forms
- **Advanced Transformations**: Implement higher-order conformal maps
- **Animation Features**: Smooth interpolation and time-evolution sequences
- **Educational Content**: More Jupyter tutorials and mathematical explanations

## 📝 **Citation**

If you use this project in academic work, please cite:
```bibtex
@software{cft_visualization_2025,
  title={CFT Conformal Group Visualization: Interactive 4D Spacetime Transformations},
  author={Your Name},
  year={2025},
  url={https://github.com/yourusername/cft}
}
```

## 📄 **License**

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🌟 **Acknowledgments**

- Inspired by the mathematical beauty of conformal field theory
- Built with modern Python scientific computing stack
- Designed for both education and research applications

---

**🎭 Transform the abstract into the beautiful. Explore conformal symmetry through nature's forms.** ✨
