"""
Conformal Group Visualization Package

A Python package for visualizing and exploring the conformal group SO(4,2) 
in 4 dimensions for Conformal Field Theory research.
"""

__version__ = "0.1.0"
__author__ = "CFT Research Team"

try:
    from .conformal import *
    from .visualization import *
    from .utils import *
except ImportError:
    # Allow imports to work when used as scripts
    pass
