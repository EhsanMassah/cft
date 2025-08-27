"""
Basic CFT Examples

This module provides basic examples for exploring conformal transformations
and their geometric interpretations in CFT.
"""

import numpy as np
from typing import Dict, List, Tuple, Any


def get_lightcone_config() -> Dict[str, Any]:
    """
    Get configuration for light cone exploration.
    
    Returns:
        Dictionary with points, transformations, and metadata
    """
    # Create points on past and future light cones
    points = []
    
    # Future light cone points (t > 0, t² = x² + y² + z²)
    for theta in np.linspace(0, 2*np.pi, 8, endpoint=False):
        for r in [0.5, 1.0, 1.5]:
            x = r * np.cos(theta)
            y = r * np.sin(theta)
            z = 0
            t = r  # Light-like condition
            points.append([t, x, y, z])
    
    # Past light cone points (t < 0)
    for theta in np.linspace(0, 2*np.pi, 8, endpoint=False):
        for r in [0.5, 1.0, 1.5]:
            x = r * np.cos(theta)
            y = r * np.sin(theta)
            z = 0
            t = -r  # Light-like condition
            points.append([t, x, y, z])
    
    return {
        'points': np.array(points),
        'description': 'Points on past and future light cones',
        'transformations': {
            'dilation': {'parameter': 0.3, 'description': 'Scale transformation'},
            'special_conformal': {
                'parameter': np.array([0.1, 0.0, 0.0, 0.0]),
                'description': 'Special conformal along time direction'
            },
            'translation': {
                'parameter': np.array([0.2, 0.3, 0.0, 0.0]),
                'description': 'Spacetime translation'
            }
        },
        'physics_notes': [
            'Light cones represent causal boundaries',
            'Conformal transformations preserve light cone structure',
            'Special conformal transformations can map light cones to themselves'
        ]
    }


def get_translation_demo() -> Dict[str, Any]:
    """
    Get configuration for translation transformation demo.
    """
    # Create a grid of spacetime points
    points = []
    
    # Regular grid in space at t=0
    for x in np.linspace(-1, 1, 5):
        for y in np.linspace(-1, 1, 5):
            for z in [-0.5, 0, 0.5]:
                points.append([0, x, y, z])
    
    # Add some timelike points
    for t in np.linspace(-0.5, 0.5, 3):
        points.append([t, 0, 0, 0])
        points.append([t, 0.5, 0.5, 0])
        points.append([t, -0.5, -0.5, 0])
    
    return {
        'points': np.array(points),
        'description': 'Grid of spacetime points for translation demo',
        'transformations': {
            'small_translation': {
                'parameter': np.array([0.1, 0.2, 0.1, 0.0]),
                'description': 'Small translation in t,x,y directions'
            },
            'large_translation': {
                'parameter': np.array([0.5, 1.0, 0.5, 0.2]),
                'description': 'Large translation in all directions'
            },
            'time_translation': {
                'parameter': np.array([1.0, 0.0, 0.0, 0.0]),
                'description': 'Pure time translation'
            },
            'space_translation': {
                'parameter': np.array([0.0, 1.0, 0.5, 0.3]),
                'description': 'Pure spatial translation'
            }
        },
        'physics_notes': [
            'Translations are the simplest conformal transformations',
            'They preserve all geometric relationships',
            'Time translations correspond to energy shifts in quantum theory',
            'Spatial translations correspond to momentum conservation'
        ]
    }


def get_rotation_demo() -> Dict[str, Any]:
    """
    Get configuration for rotation transformation demo.
    """
    # Create points that will show rotation clearly
    points = []
    
    # Points along coordinate axes
    axis_points = [
        [0, 1, 0, 0],    # x-axis
        [0, 0, 1, 0],    # y-axis  
        [0, 0, 0, 1],    # z-axis
        [0, -1, 0, 0],   # -x-axis
        [0, 0, -1, 0],   # -y-axis
        [0, 0, 0, -1],   # -z-axis
    ]
    points.extend(axis_points)
    
    # Points in coordinate planes
    plane_points = [
        [0, 1, 1, 0],    # xy-plane
        [0, 1, -1, 0],
        [0, -1, 1, 0],
        [0, -1, -1, 0],
        [0, 1, 0, 1],    # xz-plane
        [0, 1, 0, -1],
        [0, -1, 0, 1],
        [0, -1, 0, -1],
        [0, 0, 1, 1],    # yz-plane
        [0, 0, 1, -1],
        [0, 0, -1, 1],
        [0, 0, -1, -1],
    ]
    points.extend(plane_points)
    
    # Add some time-like points for Lorentz boosts
    boost_points = [
        [1, 0.5, 0, 0],
        [1, -0.5, 0, 0],
        [-1, 0.5, 0, 0],
        [-1, -0.5, 0, 0],
    ]
    points.extend(boost_points)
    
    return {
        'points': np.array(points),
        'description': 'Points arranged to demonstrate rotations and boosts',
        'transformations': {
            'xy_rotation': {
                'parameter': {'angle': np.pi/4, 'plane': (1, 2)},
                'description': '45° rotation in xy-plane'
            },
            'xz_rotation': {
                'parameter': {'angle': np.pi/3, 'plane': (1, 3)},
                'description': '60° rotation in xz-plane'
            },
            'yz_rotation': {
                'parameter': {'angle': np.pi/2, 'plane': (2, 3)},
                'description': '90° rotation in yz-plane'
            },
            'lorentz_boost': {
                'parameter': {'angle': 0.5, 'plane': (0, 1)},
                'description': 'Lorentz boost in tx-plane (rapidity = 0.5)'
            }
        },
        'physics_notes': [
            'Spatial rotations preserve timelike separations',
            'Lorentz boosts mix time and space coordinates',
            'All rotations preserve the Minkowski metric',
            'Boost parameter is rapidity, not velocity'
        ]
    }


def get_dilation_demo() -> Dict[str, Any]:
    """
    Get configuration for dilation transformation demo.
    """
    # Create points at different scales to show dilation effect
    points = []
    
    # Points at different radial distances
    for r in [0.2, 0.5, 1.0, 1.5, 2.0]:
        # Spatial points
        points.extend([
            [0, r, 0, 0],
            [0, 0, r, 0],
            [0, 0, 0, r],
            [0, r/np.sqrt(3), r/np.sqrt(3), r/np.sqrt(3)],
        ])
        
        # Timelike points
        if r < 1.5:  # Avoid too large time coordinates
            points.extend([
                [r, 0, 0, 0],
                [r, r/2, 0, 0],
            ])
    
    # Light-like points at different scales
    for r in [0.5, 1.0, 1.5]:
        points.extend([
            [r, r, 0, 0],      # Light-like
            [r, 0, r, 0],      # Light-like
            [r, 0, 0, r],      # Light-like
            [-r, r, 0, 0],     # Light-like
        ])
    
    return {
        'points': np.array(points),
        'description': 'Points at various scales to demonstrate dilation',
        'transformations': {
            'expansion': {
                'parameter': 0.5,  # e^0.5 ≈ 1.65 scale factor
                'description': 'Expansion by factor 1.65'
            },
            'contraction': {
                'parameter': -0.5,  # e^-0.5 ≈ 0.61 scale factor
                'description': 'Contraction by factor 0.61'
            },
            'large_expansion': {
                'parameter': 1.0,  # e^1.0 ≈ 2.72 scale factor
                'description': 'Large expansion by factor 2.72'
            },
            'large_contraction': {
                'parameter': -1.0,  # e^-1.0 ≈ 0.37 scale factor
                'description': 'Large contraction by factor 0.37'
            }
        },
        'physics_notes': [
            'Dilations preserve angles but change distances',
            'They are generated by the dilatation operator D',
            'Scale invariance is a key feature of CFTs',
            'Dilation parameter λ gives scale factor e^λ'
        ]
    }


def get_special_conformal_demo() -> Dict[str, Any]:
    """
    Get configuration for special conformal transformation demo.
    """
    # Create points that show special conformal transformations clearly
    points = []
    
    # Points near the origin (transform more gently)
    origin_region = [
        [0, 0, 0, 0],      # Origin
        [0, 0.2, 0, 0],    # Small x
        [0, 0, 0.2, 0],    # Small y
        [0, 0, 0, 0.2],    # Small z
        [0.1, 0.1, 0.1, 0.1],  # Small 4-vector
    ]
    points.extend(origin_region)
    
    # Points at unit distance
    unit_points = [
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
        [0, -1, 0, 0],
        [0, 0, -1, 0],
        [0, 0, 0, -1],
    ]
    points.extend(unit_points)
    
    # Points on a circle in xy-plane
    for theta in np.linspace(0, 2*np.pi, 8, endpoint=False):
        r = 0.8
        x = r * np.cos(theta)
        y = r * np.sin(theta)
        points.append([0, x, y, 0])
    
    # Some timelike points (but avoid points that might go to infinity)
    timelike_points = [
        [0.5, 0.3, 0, 0],
        [0.5, 0, 0.3, 0],
        [-0.5, 0.3, 0, 0],
        [-0.5, 0, 0.3, 0],
    ]
    points.extend(timelike_points)
    
    return {
        'points': np.array(points),
        'description': 'Points for demonstrating special conformal transformations',
        'transformations': {
            'mild_x_direction': {
                'parameter': np.array([0.0, 0.2, 0.0, 0.0]),
                'description': 'Mild special conformal in x-direction'
            },
            'mild_y_direction': {
                'parameter': np.array([0.0, 0.0, 0.2, 0.0]),
                'description': 'Mild special conformal in y-direction'
            },
            'time_direction': {
                'parameter': np.array([0.1, 0.0, 0.0, 0.0]),
                'description': 'Special conformal in time direction'
            },
            'mixed_direction': {
                'parameter': np.array([0.05, 0.1, 0.1, 0.0]),
                'description': 'Mixed special conformal transformation'
            }
        },
        'physics_notes': [
            'Special conformal transformations are the most complex',
            'They can be understood as inversion + translation + inversion',
            'Some points may be mapped to infinity',
            'They complete the conformal group to 15 generators',
            'In radial quantization, they correspond to L₋ₙ modes'
        ]
    }


def get_composition_demo() -> Dict[str, Any]:
    """
    Get configuration for demonstrating transformation composition.
    """
    # Simple set of well-behaved points
    points = [
        [0, 0, 0, 0],      # Origin
        [0, 1, 0, 0],      # Unit x
        [0, 0, 1, 0],      # Unit y
        [0, 0, 0, 1],      # Unit z
        [0, 0.5, 0.5, 0],  # xy diagonal
        [0, 0.5, 0, 0.5],  # xz diagonal
        [0, 0, 0.5, 0.5],  # yz diagonal
        [0.2, 0.3, 0.4, 0.1],  # General point
        [-0.2, 0.3, -0.4, 0.1], # Another general point
    ]
    
    return {
        'points': np.array(points),
        'description': 'Simple points for demonstrating transformation composition',
        'transformation_sequences': {
            'translate_then_rotate': {
                'steps': [
                    {'type': 'translation', 'parameter': np.array([0.1, 0.3, 0.2, 0.0])},
                    {'type': 'rotation', 'parameter': {'angle': np.pi/4, 'plane': (1, 2)}},
                ],
                'description': 'First translate, then rotate'
            },
            'rotate_then_translate': {
                'steps': [
                    {'type': 'rotation', 'parameter': {'angle': np.pi/4, 'plane': (1, 2)}},
                    {'type': 'translation', 'parameter': np.array([0.1, 0.3, 0.2, 0.0])},
                ],
                'description': 'First rotate, then translate (different result!)'
            },
            'scale_rotate_translate': {
                'steps': [
                    {'type': 'dilation', 'parameter': 0.3},
                    {'type': 'rotation', 'parameter': {'angle': np.pi/6, 'plane': (1, 2)}},
                    {'type': 'translation', 'parameter': np.array([0.2, 0.1, 0.1, 0.0])},
                ],
                'description': 'Scale, then rotate, then translate'
            },
            'full_conformal': {
                'steps': [
                    {'type': 'translation', 'parameter': np.array([0.1, 0.1, 0.0, 0.0])},
                    {'type': 'rotation', 'parameter': {'angle': np.pi/8, 'plane': (1, 2)}},
                    {'type': 'dilation', 'parameter': 0.2},
                    {'type': 'special_conformal', 'parameter': np.array([0.0, 0.05, 0.05, 0.0])},
                ],
                'description': 'Full conformal transformation sequence'
            }
        },
        'physics_notes': [
            'Order matters in group composition (non-abelian)',
            'Translation + Rotation ≠ Rotation + Translation',
            'The conformal group has 15 generators in 4D',
            'Composition can create complex geometric effects',
            'Physical processes often involve composed transformations'
        ]
    }


# Convenience function to get all examples
def get_all_basic_examples() -> Dict[str, Dict[str, Any]]:
    """Get all basic example configurations."""
    return {
        'lightcone': get_lightcone_config(),
        'translation': get_translation_demo(),
        'rotation': get_rotation_demo(),
        'dilation': get_dilation_demo(),
        'special_conformal': get_special_conformal_demo(),
        'composition': get_composition_demo(),
    }
