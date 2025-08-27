# CFT Example Configurations

This directory contains example configurations and datasets for exploring conformal group transformations in various CFT scenarios.

## Available Examples

### 1. Basic Transformations (`basic_examples.py`)
- Simple translation, rotation, dilation examples
- Light cone point configurations
- Basic parameter exploration

### 2. AdS/CFT Examples (`ads_cft_examples.py`)
- AdS boundary point configurations
- Bulk-to-boundary transformation examples
- Conformal compactification scenarios

### 3. Correlation Function Examples (`correlation_examples.py`)
- Point configurations for n-point correlators
- Cross-ratio calculations
- Conformal invariant quantities

### 4. Custom Scenarios (`custom_scenarios.py`)
- Template for creating your own configurations
- Parameter sweep utilities
- Batch transformation tools

## Usage

Import the examples in your notebooks:

```python
import sys
sys.path.append('../examples')

from basic_examples import get_lightcone_config, get_translation_demo
from correlation_examples import get_four_point_config
```

Each example module provides:
- Point configurations as numpy arrays
- Suggested transformation parameters
- Visualization presets
- Physical interpretations
