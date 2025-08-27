# CFT Conformal Group Visualization

An interactive Python workspace for visualizing and exploring the conformal group SO(4,2) in 4 dimensions for Conformal Field Theory research.

## ✨ Features

- **🎛️ Interactive Visualizations**: 3D plots of conformal transformations using Plotly
- **🔧 Parameter Exploration**: Jupyter notebooks with widgets for real-time parameter manipulation
- **🧮 Mathematical Tools**: Group theory calculations and conformal transformation utilities
- **📚 Educational Examples**: Pre-built examples for common CFT scenarios
- **🎯 Complete Workspace**: Ready-to-use environment with all dependencies

## 🚀 Quick Start

### Option 1: Using the Launcher Script (Recommended)
```bash
./launch.sh
```

### Option 2: Manual Setup
```bash
# Activate the virtual environment
source .venv/bin/activate

# Install dependencies (if not already installed)
pip install -r requirements.txt

# Start Jupyter Lab
jupyter lab
```

### Option 3: Test the Setup
```bash
# Run the test script to verify everything works
python test_setup.py
```

## 📁 Project Structure

```
cft/
├── 📓 notebooks/           # Interactive Jupyter notebooks
│   ├── conformal_group_basics.ipynb      # Introduction and fundamentals
│   └── parameter_exploration.ipynb       # Interactive parameter control
├── 🐍 src/                # Core Python modules
│   ├── conformal/         # Conformal group mathematics
│   ├── visualization/     # Interactive visualization tools
│   └── utils/            # Helper functions and utilities
├── 📂 examples/          # Example scripts and configurations
│   ├── basic_examples.py  # Basic usage examples
│   └── README.md         # Examples documentation
├── 📖 docs/             # Documentation
│   └── mathematical_background.md  # Mathematical theory
├── 🧪 test_setup.py     # Verification script
├── 🚀 launch.sh         # Easy launcher script
└── 📋 requirements.txt  # Python dependencies
```

## 🎓 Getting Started Guide

### 1. **Start with the Basics** (`notebooks/conformal_group_basics.ipynb`)
Learn about:
- The four types of conformal transformations
- 3D visualization of spacetime points
- Basic group operations and composition
- Light cone preservation

### 2. **Interactive Exploration** (`notebooks/parameter_exploration.ipynb`)
Use interactive tools for:
- Real-time parameter manipulation with sliders
- Orbit visualization under parameter flows
- Pre-configured CFT scenarios
- Transformation composition and logging

### 3. **Run Examples** (`examples/basic_examples.py`)
```bash
python examples/basic_examples.py
```

## 🧮 Mathematical Background

This workspace focuses on the **conformal group SO(4,2)** which consists of:

### The Four Types of Conformal Transformations:

1. **🚀 Translations** `P_μ`: `x^μ → x^μ + a^μ`
   - Simple shifts in spacetime coordinates
   - 4 generators (one for each spacetime direction)

2. **🔄 Lorentz Transformations** `M_μν`: Rotations and boosts  
   - Spatial rotations in 3D space
   - Lorentz boosts mixing time and space
   - 6 generators total

3. **📏 Dilations** `D`: `x^μ → λ x^μ`
   - Uniform scaling transformations
   - 1 generator (scale parameter)

4. **✨ Special Conformal** `K_μ`: Most complex transformations
   - Can be understood as: inversion → translation → inversion
   - 4 generators

**Total: 15 generators** forming the complete conformal algebra.

## 🎛️ Interactive Features

### Master Control Panel
- Simultaneous control of all transformation parameters
- Real-time visualization updates
- Tabbed interface for organized parameter management

### Orbit Explorer
- Visualize continuous parameter flows
- See how points move under one-parameter groups
- Understand geometric structure of transformations

### Preset Scenarios
- Light cone points
- Timelike curves  
- Spacelike surfaces
- Conformal compactification examples

### Transformation Logger
- Build complex transformations step-by-step
- Analyze composition of multiple transformations
- Save and load transformation sequences

## 🔬 Core Modules

### `conformal` - Group Mathematics
```python
from conformal import ConformalGroup

cg = ConformalGroup(dimension=4)
T = cg.translation([0.1, 0.2, 0.0, 0.0])
R = cg.rotation(np.pi/4, (1, 2))
composed = cg.compose_transformations(T, R)
```

### `visualization` - Interactive Plots
```python
from visualization import ConformalVisualizer

viz = ConformalVisualizer(dimension=4)
fig = viz.plot_spacetime_points(points, transformations=[T], labels=["Translation"])
fig.show()
```

### `utils` - Helper Functions
```python
from utils import generate_conformal_orbit, calculate_invariants

orbit = generate_conformal_orbit(start_point, 'dilation', parameters, cg)
invariants = calculate_invariants(points)
```

## 📦 Dependencies

Core scientific computing stack:
- **NumPy**: Numerical computations
- **SciPy**: Advanced mathematical functions  
- **Matplotlib**: Basic plotting
- **Plotly**: Interactive 3D visualizations
- **SymPy**: Symbolic mathematics

Interactive computing:
- **Jupyter Lab**: Interactive notebooks
- **IPywidgets**: Interactive widgets for parameter control

Additional tools:
- **Pandas**: Data manipulation
- **NetworkX**: Graph visualization for algebra structure
- **Dash**: Web-based interactive applications

## 🎯 Usage Examples

### Basic Transformation
```python
import numpy as np
from conformal import ConformalGroup
from visualization import ConformalVisualizer, create_test_points

# Initialize
cg = ConformalGroup(dimension=4)
viz = ConformalVisualizer(dimension=4)

# Create test points
points = create_test_points(n_points=20)

# Apply translation
translation = np.array([0.2, 1.0, 0.5, 0.0])
T = cg.translation(translation)

# Visualize
fig = viz.plot_spacetime_points(points, transformations=[T], labels=["Translation"])
fig.show()
```

### Interactive Parameter Control
```python
from ipywidgets import interact, FloatSlider

def interactive_dilation(lambda_param=0.0):
    D = cg.dilation(lambda_param)
    fig = viz.plot_spacetime_points(points, transformations=[D])
    fig.show()

interact(interactive_dilation,
         lambda_param=FloatSlider(min=-1, max=1, step=0.1, value=0))
```

## 🔍 Key Insights to Explore

1. **🔗 Non-Abelian Structure**: Order of composition matters
2. **📐 Conformal Invariance**: Angles and causal structure preserved  
3. **🌊 Continuous Flows**: Understand parameter space geometry
4. **⚖️ Invariant Quantities**: What remains unchanged under transformations
5. **🔄 Group Actions**: How transformations act on different point configurations

## 🚀 Advanced Usage

### Create Custom Scenarios
```python
# Define your own point configurations
my_points = np.array([
    [0.0, 1.0, 0.0, 0.0],  # Point on x-axis
    [1.0, 1.0, 0.0, 0.0],  # Light-like separated
    [0.0, 0.0, 1.0, 0.0],  # Point on y-axis
])

# Apply multiple transformations
T = cg.translation([0.1, 0.0, 0.0, 0.0])
R = cg.rotation(np.pi/6, (1, 2))
D = cg.dilation(0.2)
composed = cg.compose_transformations(T, R, D)
```

### Build Interactive Dashboards
The codebase includes components for building custom Dash applications with real-time parameter control.

## 📚 Learn More

- **📖 Mathematical Background**: `docs/mathematical_background.md`
- **🔬 Examples**: `examples/` directory
- **📓 Notebooks**: `notebooks/` directory
- **🧪 Tests**: Run `python test_setup.py`

## 🆘 Troubleshooting

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt

# Test the setup
python test_setup.py
```

### Jupyter Issues
```bash
# Enable widgets extension
jupyter nbextension enable --py widgetsnbextension --sys-prefix

# Restart Jupyter
jupyter lab --ip=127.0.0.1
```

### Visualization Problems
- Make sure Plotly is installed: `pip install plotly>=5.0.0`
- For Jupyter, ensure widgets are enabled
- Check browser compatibility (Chrome/Firefox recommended)

## 🎯 Perfect For

- **🎓 Students** learning conformal field theory
- **🔬 Researchers** exploring conformal transformations  
- **👨‍🏫 Educators** teaching group theory and CFT
- **💻 Developers** building CFT applications
- **🤔 Anyone** curious about the mathematical beauty of conformal symmetry

## 🏆 What Makes This Special

✅ **Complete mathematical implementation** of SO(4,2)  
✅ **Real-time interactive visualizations** with parameter control  
✅ **Educational focus** with extensive documentation  
✅ **Ready-to-use workspace** with all dependencies configured  
✅ **Extensible architecture** for advanced research  

---

**🚀 Ready to explore the beautiful mathematics of conformal symmetry? Run `./launch.sh` and dive in!** 

For questions or contributions, feel free to explore the codebase and documentation.
