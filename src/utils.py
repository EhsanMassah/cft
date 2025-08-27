"""
Utility Functions for Conformal Group Visualization

Helper functions and utilities for working with conformal transformations.
"""

import numpy as np
from typing import List, Tuple, Dict, Any, Callable
import json


def generate_random_spacetime_points(n_points: int = 100, 
                                   bounds: Dict[str, Tuple[float, float]] = None) -> np.ndarray:
    """
    Generate random spacetime points within specified bounds.
    
    Args:
        n_points: Number of points to generate
        bounds: Dictionary with 't', 'x', 'y', 'z' keys and (min, max) tuples
        
    Returns:
        Array of 4D points [t, x, y, z]
    """
    if bounds is None:
        bounds = {'t': (-2, 2), 'x': (-3, 3), 'y': (-3, 3), 'z': (-3, 3)}
    
    points = np.zeros((n_points, 4))
    
    for i, coord in enumerate(['t', 'x', 'y', 'z']):
        min_val, max_val = bounds[coord]
        points[:, i] = np.random.uniform(min_val, max_val, n_points)
    
    return points


def compute_invariant_interval(point1: np.ndarray, point2: np.ndarray) -> float:
    """
    Compute Minkowski invariant interval between two points.
    
    Args:
        point1, point2: 4D spacetime points [t, x, y, z]
        
    Returns:
        Invariant interval
    """
    diff = point2 - point1
    return -(diff[0]**2) + diff[1]**2 + diff[2]**2 + diff[3]**2


def classify_interval(interval: float, tolerance: float = 1e-10) -> str:
    """
    Classify the type of spacetime interval.
    
    Args:
        interval: Invariant interval
        tolerance: Numerical tolerance
        
    Returns:
        'timelike', 'spacelike', or 'lightlike'
    """
    if abs(interval) < tolerance:
        return 'lightlike'
    elif interval < 0:
        return 'timelike'
    else:
        return 'spacelike'


def format_point(point: np.ndarray, precision: int = 3) -> str:
    """
    Format a 4D point for display.
    
    Args:
        point: 4D spacetime point
        precision: Number of decimal places
        
    Returns:
        Formatted string
    """
    t, x, y, z = point
    return f"(t={t:.{precision}f}, x={x:.{precision}f}, y={y:.{precision}f}, z={z:.{precision}f})"


# Common parameter presets
PARAMETER_PRESETS = {
    "identity": {
        "translation": [0, 0, 0, 0],
        "rotation_xy": 0,
        "dilation": 0,
        "special_conformal": [0, 0, 0, 0]
    },
    "small_translation": {
        "translation": [0, 0.5, 0, 0],
        "rotation_xy": 0,
        "dilation": 0,
        "special_conformal": [0, 0, 0, 0]
    },
    "spatial_rotation": {
        "translation": [0, 0, 0, 0],
        "rotation_xy": np.pi/4,
        "dilation": 0,
        "special_conformal": [0, 0, 0, 0]
    }
}
