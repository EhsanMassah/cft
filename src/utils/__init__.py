"""
Utility Functions for CFT Conformal Group Analysis

Helper functions and utilities for working with conformal transformations,
data processing, and mathematical calculations.
"""

import numpy as np
from typing import List, Tuple, Dict, Any, Optional, Union
import json
import pickle


def save_transformation_data(transformations: List[np.ndarray], 
                           filename: str, 
                           format: str = 'pickle') -> None:
    """
    Save transformation matrices to file.
    
    Args:
        transformations: List of transformation matrices
        filename: Output filename
        format: File format ('pickle', 'json', 'npy')
    """
    if format == 'pickle':
        with open(filename, 'wb') as f:
            pickle.dump(transformations, f)
    elif format == 'npy':
        np.save(filename, np.array(transformations))
    elif format == 'json':
        # Convert to lists for JSON serialization
        json_data = [t.tolist() for t in transformations]
        with open(filename, 'w') as f:
            json.dump(json_data, f, indent=2)
    else:
        raise ValueError(f"Unsupported format: {format}")


def load_transformation_data(filename: str, format: str = 'pickle') -> List[np.ndarray]:
    """
    Load transformation matrices from file.
    
    Args:
        filename: Input filename
        format: File format ('pickle', 'json', 'npy')
        
    Returns:
        List of transformation matrices
    """
    if format == 'pickle':
        with open(filename, 'rb') as f:
            return pickle.load(f)
    elif format == 'npy':
        return [np.array(t) for t in np.load(filename)]
    elif format == 'json':
        with open(filename, 'r') as f:
            json_data = json.load(f)
        return [np.array(t) for t in json_data]
    else:
        raise ValueError(f"Unsupported format: {format}")


def minkowski_distance(p1: np.ndarray, p2: np.ndarray) -> float:
    """
    Calculate Minkowski spacetime distance between two points.
    
    Args:
        p1, p2: 4D spacetime points [t, x, y, z]
        
    Returns:
        Minkowski distance
    """
    if len(p1) != 4 or len(p2) != 4:
        raise ValueError("Points must be 4-dimensional")
        
    diff = p2 - p1
    # ds² = -dt² + dx² + dy² + dz²
    return np.sqrt(-diff[0]**2 + diff[1]**2 + diff[2]**2 + diff[3]**2)


def is_lightlike(vector: np.ndarray, tolerance: float = 1e-10) -> bool:
    """
    Check if a vector is light-like (null).
    
    Args:
        vector: 4D spacetime vector
        tolerance: Numerical tolerance
        
    Returns:
        True if vector is light-like
    """
    if len(vector) != 4:
        raise ValueError("Vector must be 4-dimensional")
        
    norm_squared = -vector[0]**2 + vector[1]**2 + vector[2]**2 + vector[3]**2
    return abs(norm_squared) < tolerance


def is_timelike(vector: np.ndarray) -> bool:
    """
    Check if a vector is time-like.
    
    Args:
        vector: 4D spacetime vector
        
    Returns:
        True if vector is time-like
    """
    if len(vector) != 4:
        raise ValueError("Vector must be 4-dimensional")
        
    norm_squared = -vector[0]**2 + vector[1]**2 + vector[2]**2 + vector[3]**2
    return norm_squared < 0


def is_spacelike(vector: np.ndarray) -> bool:
    """
    Check if a vector is space-like.
    
    Args:
        vector: 4D spacetime vector
        
    Returns:
        True if vector is space-like
    """
    if len(vector) != 4:
        raise ValueError("Vector must be 4-dimensional")
        
    norm_squared = -vector[0]**2 + vector[1]**2 + vector[2]**2 + vector[3]**2
    return norm_squared > 0


def create_parameter_grid(parameter_ranges: Dict[str, Tuple[float, float, int]]) -> Dict[str, np.ndarray]:
    """
    Create parameter grids for systematic exploration.
    
    Args:
        parameter_ranges: Dict mapping parameter names to (min, max, num_points)
        
    Returns:
        Dictionary of parameter arrays
    """
    grids = {}
    for param, (min_val, max_val, num_points) in parameter_ranges.items():
        grids[param] = np.linspace(min_val, max_val, num_points)
    return grids


def batch_transform_points(points: np.ndarray, 
                          transformations: List[np.ndarray],
                          conformal_group) -> List[np.ndarray]:
    """
    Apply multiple transformations to multiple points efficiently.
    
    Args:
        points: Array of 4D spacetime points
        transformations: List of transformation matrices
        conformal_group: ConformalGroup instance
        
    Returns:
        List of transformed point arrays
    """
    results = []
    
    for transform in transformations:
        transformed_points = []
        for point in points:
            try:
                transformed = conformal_group.apply_to_point(point, transform)
                transformed_points.append(transformed)
            except ValueError:
                # Handle points that go to infinity
                transformed_points.append(np.array([np.inf, np.inf, np.inf, np.inf]))
        
        results.append(np.array(transformed_points))
    
    return results


def calculate_invariants(points: np.ndarray) -> Dict[str, np.ndarray]:
    """
    Calculate conformal invariants for a set of points.
    
    Args:
        points: Array of 4D spacetime points
        
    Returns:
        Dictionary of invariant quantities
    """
    n_points = len(points)
    invariants = {}
    
    # Cross-ratios for sets of 4 points
    if n_points >= 4:
        cross_ratios = []
        # This is a simplified version - full cross-ratio calculation 
        # would be more complex for spacetime points
        for i in range(0, min(n_points-3, 10)):  # Limit to avoid too many calculations
            p1, p2, p3, p4 = points[i:i+4]
            # Placeholder for proper cross-ratio calculation
            cr = np.linalg.norm(p1 - p3) * np.linalg.norm(p2 - p4) / \
                 (np.linalg.norm(p1 - p2) * np.linalg.norm(p3 - p4))
            cross_ratios.append(cr)
        invariants['cross_ratios'] = np.array(cross_ratios)
    
    # Angles between vectors (conformal invariant under certain conditions)
    if n_points >= 3:
        angles = []
        for i in range(min(n_points-2, 10)):
            v1 = points[i+1] - points[i]
            v2 = points[i+2] - points[i]
            
            # Calculate angle using Minkowski inner product
            dot_product = -v1[0]*v2[0] + v1[1]*v2[1] + v1[2]*v2[2] + v1[3]*v2[3]
            norm1 = np.sqrt(abs(-v1[0]**2 + v1[1]**2 + v1[2]**2 + v1[3]**2))
            norm2 = np.sqrt(abs(-v2[0]**2 + v2[1]**2 + v2[2]**2 + v2[3]**2))
            
            if norm1 > 0 and norm2 > 0:
                cos_angle = dot_product / (norm1 * norm2)
                angle = np.arccos(np.clip(cos_angle, -1, 1))
                angles.append(angle)
                
        invariants['angles'] = np.array(angles)
    
    return invariants


def generate_conformal_orbit(initial_point: np.ndarray,
                           transformation_type: str,
                           parameters: np.ndarray,
                           conformal_group) -> np.ndarray:
    """
    Generate the orbit of a point under a one-parameter group of transformations.
    
    Args:
        initial_point: Starting 4D point
        transformation_type: Type of transformation ('translation', 'rotation', etc.)
        parameters: Array of parameter values
        conformal_group: ConformalGroup instance
        
    Returns:
        Array of points along the orbit
    """
    orbit = []
    
    for param in parameters:
        if transformation_type == 'translation':
            # Default translation along x-axis
            transform = conformal_group.translation(np.array([0, param, 0, 0]))
        elif transformation_type == 'dilation':
            transform = conformal_group.dilation(param)
        elif transformation_type == 'rotation_xy':
            transform = conformal_group.rotation(param, (1, 2))  # x-y plane rotation
        elif transformation_type == 'special_conformal':
            transform = conformal_group.special_conformal(np.array([param, 0, 0, 0]))
        else:
            raise ValueError(f"Unknown transformation type: {transformation_type}")
        
        try:
            transformed = conformal_group.apply_to_point(initial_point, transform)
            orbit.append(transformed)
        except ValueError:
            # Stop if point goes to infinity
            break
    
    return np.array(orbit)


class TransformationLogger:
    """
    Class for logging and analyzing sequences of transformations.
    """
    
    def __init__(self):
        self.log = []
        
    def add_transformation(self, transform: np.ndarray, 
                          transform_type: str, 
                          parameters: Dict[str, Any]) -> None:
        """Add a transformation to the log."""
        entry = {
            'matrix': transform,
            'type': transform_type,
            'parameters': parameters,
            'timestamp': len(self.log)
        }
        self.log.append(entry)
    
    def get_composition(self) -> np.ndarray:
        """Get the composition of all logged transformations."""
        if not self.log:
            return np.eye(6)  # Identity for 6D embedding space
            
        result = self.log[0]['matrix']
        for entry in self.log[1:]:
            result = result @ entry['matrix']
        return result
    
    def clear_log(self) -> None:
        """Clear the transformation log."""
        self.log = []
    
    def save_log(self, filename: str) -> None:
        """Save the transformation log to file."""
        # Convert matrices to lists for JSON serialization
        json_log = []
        for entry in self.log:
            json_entry = entry.copy()
            json_entry['matrix'] = entry['matrix'].tolist()
            json_log.append(json_entry)
            
        with open(filename, 'w') as f:
            json.dump(json_log, f, indent=2)


def create_standard_test_configurations() -> Dict[str, Dict[str, Any]]:
    """
    Create standard test configurations for common CFT scenarios.
    
    Returns:
        Dictionary of test configurations
    """
    return {
        'lightcone_points': {
            'description': 'Points on past and future light cones',
            'points': [
                [1, 1, 0, 0], [1, -1, 0, 0], [1, 0, 1, 0], [1, 0, -1, 0],
                [-1, 1, 0, 0], [-1, -1, 0, 0], [-1, 0, 1, 0], [-1, 0, -1, 0]
            ],
            'transformations': ['dilation', 'special_conformal']
        },
        
        'timelike_curve': {
            'description': 'Points along a timelike worldline',
            'points': [[t, 0, 0, 0] for t in np.linspace(-2, 2, 20)],
            'transformations': ['translation', 'lorentz_boost']
        },
        
        'spacelike_surface': {
            'description': 'Points on a spacelike hypersurface (t=0)',
            'points': [[0, x, y, 0] for x in np.linspace(-1, 1, 5) 
                      for y in np.linspace(-1, 1, 5)],
            'transformations': ['rotation', 'dilation', 'special_conformal']
        },
        
        'conformal_compactification': {
            'description': 'Points for studying conformal compactification',
            'points': [[0, r*np.cos(theta), r*np.sin(theta), 0] 
                      for r in [0.1, 0.5, 1.0, 2.0, 5.0] 
                      for theta in np.linspace(0, 2*np.pi, 8)],
            'transformations': ['inversion', 'translation']
        }
    }
