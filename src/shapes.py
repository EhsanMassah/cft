"""
Shape Generation for CFT Visualizations

This module creates interesting 3D shapes (animals, objects) for visualizing
conformal transformations instead of random points.
"""

import numpy as np
from typing import List, Tuple


def create_butterfly_shape(n_points=50, scale=1.0):
    """Create a highly detailed 3D butterfly shape with realistic wing structure."""
    # Create more points for wing detail
    t = np.linspace(0, 2*np.pi, n_points//2)
    
    # Upper wings (larger, more detailed)
    upper_x = np.sin(t) * (np.exp(np.cos(t)) - 2*np.cos(4*t) - np.sin(t/12)**5)
    upper_y = np.cos(t) * (np.exp(np.cos(t)) - 2*np.cos(4*t) - np.sin(t/12)**5)
    upper_z = 0.4 * np.sin(2*t) * np.cos(t) + 0.2
    
    # Lower wings (smaller, offset)
    t_lower = np.linspace(0, 2*np.pi, n_points//2)
    lower_x = 0.7 * np.sin(t_lower) * (np.exp(np.cos(t_lower)) - np.cos(3*t_lower))
    lower_y = 0.7 * np.cos(t_lower) * (np.exp(np.cos(t_lower)) - np.cos(3*t_lower))
    lower_z = 0.3 * np.sin(2*t_lower) * np.cos(t_lower) - 0.2
    
    # Combine wings
    x = np.concatenate([upper_x, lower_x])
    y = np.concatenate([upper_y, lower_y])
    z = np.concatenate([upper_z, lower_z])
    
    # Add body points along the center
    body_t = np.linspace(-1, 1, n_points//10)
    body_x = np.zeros_like(body_t)
    body_y = body_t * 0.5
    body_z = np.zeros_like(body_t)
    
    # Combine all points
    all_x = np.concatenate([x, body_x])
    all_y = np.concatenate([y, body_y])
    all_z = np.concatenate([z, body_z])
    
    n_total = len(all_x)
    points = np.zeros((n_total, 4))
    points[:, 0] = 0  # time coordinate
    points[:, 1] = scale * all_x
    points[:, 2] = scale * all_y
    points[:, 3] = scale * all_z
    
    return points


def create_fish_shape(n_points=60, scale=1.0):
    """Create a highly detailed 3D fish shape with fins and tail."""
    # Main body (elongated with taper)
    t_body = np.linspace(0, 2*np.pi, n_points//2)
    body_x = 2.0 * np.cos(t_body) * (1 - 0.3 * np.abs(np.cos(t_body)))
    body_y = 0.8 * np.sin(t_body) * (1 - 0.4 * np.abs(np.cos(t_body)))
    body_z = 0.5 * np.sin(2*t_body) * np.exp(-np.abs(np.cos(t_body)))
    
    # Tail fin (fan-shaped)
    t_tail = np.linspace(-np.pi/3, np.pi/3, n_points//6)
    tail_x = -2.5 + 0.3 * np.cos(3*t_tail)
    tail_y = 1.2 * np.sin(t_tail) * (1 + 0.5 * np.cos(2*t_tail))
    tail_z = 0.3 * np.sin(2*t_tail)
    
    # Dorsal fin (top)
    t_dorsal = np.linspace(-np.pi/4, np.pi/4, n_points//8)
    dorsal_x = 0.5 * np.cos(t_dorsal)
    dorsal_y = 0.2 * np.sin(t_dorsal)
    dorsal_z = 0.8 + 0.4 * np.sin(2*t_dorsal)
    
    # Pectoral fins (side)
    t_pec = np.linspace(0, np.pi, n_points//8)
    pec_x = 0.8 + 0.3 * np.cos(t_pec)
    pec_y = 0.6 * np.sin(t_pec)
    pec_z = 0.1 * np.sin(2*t_pec)
    
    # Combine all parts
    all_x = np.concatenate([body_x, tail_x, dorsal_x, pec_x, pec_x])
    all_y = np.concatenate([body_y, tail_y, dorsal_y, pec_y, -pec_y])  # Mirror pectoral fins
    all_z = np.concatenate([body_z, tail_z, dorsal_z, pec_z, pec_z])
    
    n_total = len(all_x)
    points = np.zeros((n_total, 4))
    points[:, 0] = 0  # time coordinate
    points[:, 1] = scale * all_x
    points[:, 2] = scale * all_y
    points[:, 3] = scale * all_z
    
    return points


def create_flower_shape(n_points=80, scale=1.0):
    """Create a detailed 3D flower with multiple petals and center."""
    # Main petals (rose-like)
    t = np.linspace(0, 4*np.pi, n_points//2)  # More rotations for detail
    
    # Outer petals
    r_outer = 1.0 + 0.4 * np.sin(6*t) + 0.2 * np.sin(12*t)  # Petal variations
    x_outer = r_outer * np.cos(t) * (1 + 0.3 * np.sin(3*t))
    y_outer = r_outer * np.sin(t) * (1 + 0.3 * np.sin(3*t))
    z_outer = 0.3 * np.sin(6*t) * np.exp(-t/8)
    
    # Inner petals (smaller)
    t_inner = np.linspace(0, 4*np.pi, n_points//3)
    r_inner = 0.6 + 0.2 * np.sin(8*t_inner)
    x_inner = r_inner * np.cos(t_inner + np.pi/6)
    y_inner = r_inner * np.sin(t_inner + np.pi/6)
    z_inner = 0.1 + 0.2 * np.sin(8*t_inner)
    
    # Flower center (stamen area)
    t_center = np.linspace(0, 2*np.pi, n_points//6)
    x_center = 0.2 * np.cos(t_center) + 0.05 * np.random.randn(len(t_center))
    y_center = 0.2 * np.sin(t_center) + 0.05 * np.random.randn(len(t_center))
    z_center = 0.3 + 0.1 * np.random.randn(len(t_center))
    
    # Combine all parts
    all_x = np.concatenate([x_outer, x_inner, x_center])
    all_y = np.concatenate([y_outer, y_inner, y_center])
    all_z = np.concatenate([z_outer, z_inner, z_center])
    
    n_total = len(all_x)
    points = np.zeros((n_total, 4))
    points[:, 0] = 0  # time coordinate
    points[:, 1] = scale * all_x
    points[:, 2] = scale * all_y
    points[:, 3] = scale * all_z
    
    return points


def create_spiral_shell(n_points: int = 80, scale: float = 1.0) -> np.ndarray:
    """
    Create a 3D spiral shell shape in spacetime.
    
    Args:
        n_points: Number of points to generate
        scale: Overall size scale
        
    Returns:
        Array of 4D spacetime points [t, x, y, z]
    """
    points = []
    
    # Logarithmic spiral shell
    t_params = np.linspace(0, 4*np.pi, n_points)
    
    for t in t_params:
        # Logarithmic spiral with increasing radius
        r = scale * 0.2 * np.exp(0.2 * t)
        x = r * np.cos(t)
        y = r * np.sin(t)
        z = scale * 0.1 * t  # Rising spiral
        time = 0.0
        
        points.append([time, x, y, z])
    
    return np.array(points)


def create_heart_shape(n_points=40, scale=1.0):
    """Create a highly detailed 3D heart shape with depth and curves."""
    t = np.linspace(0, 2*np.pi, n_points)
    
    # Classic heart equation with 3D depth
    x = 16 * np.sin(t)**3
    y = 13 * np.cos(t) - 5 * np.cos(2*t) - 2 * np.cos(3*t) - np.cos(4*t)
    z = 8 * np.sin(t) * np.cos(t/2) * np.exp(-t/6)  # Add depth variation
    
    # Add inner heart cavity for more realism
    t_inner = np.linspace(0, 2*np.pi, n_points//3)
    x_inner = 8 * np.sin(t_inner)**3
    y_inner = 6 * np.cos(t_inner) - 2 * np.cos(2*t_inner) - np.cos(3*t_inner)
    z_inner = 2 * np.sin(t_inner) * np.cos(t_inner/2)
    
    # Combine outer and inner points
    all_x = np.concatenate([x, x_inner])
    all_y = np.concatenate([y, y_inner])
    all_z = np.concatenate([z, z_inner])
    
    # Normalize and scale
    all_x = all_x / 20.0  # Scale down from original size
    all_y = all_y / 20.0
    all_z = all_z / 20.0
    
    n_total = len(all_x)
    points = np.zeros((n_total, 4))
    points[:, 0] = 0  # time coordinate
    points[:, 1] = scale * all_x
    points[:, 2] = scale * all_y
    points[:, 3] = scale * all_z
    
    return points


def create_trefoil_knot(n_points: int = 100, scale: float = 1.0) -> np.ndarray:
    """
    Create a trefoil knot shape in spacetime.
    
    Args:
        n_points: Number of points to generate
        scale: Overall size scale
        
    Returns:
        Array of 4D spacetime points [t, x, y, z]
    """
    points = []
    
    # Trefoil knot parameters
    t_params = np.linspace(0, 2*np.pi, n_points)
    
    for t in t_params:
        # Trefoil knot parametric equations
        x = scale * np.sin(t) + 2*np.sin(2*t)
        y = scale * np.cos(t) - 2*np.cos(2*t)
        z = scale * -np.sin(3*t)
        time = 0.0
        
        points.append([time, x, y, z])
    
    return np.array(points)


def create_dragon_curve_3d(n_points: int = 64, scale: float = 1.0) -> np.ndarray:
    """
    Create a 3D dragon curve fractal in spacetime.
    
    Args:
        n_points: Number of points to generate (should be power of 2)
        scale: Overall size scale
        
    Returns:
        Array of 4D spacetime points [t, x, y, z]
    """
    # Generate dragon curve sequence
    def dragon_sequence(n):
        if n == 0:
            return [1]  # R (right turn)
        else:
            prev = dragon_sequence(n-1)
            return prev + [1] + [-x for x in reversed(prev)]
    
    # Get directions
    n_iterations = int(np.log2(n_points)) if n_points > 0 else 6
    turns = dragon_sequence(n_iterations)
    
    # Generate points
    points = []
    x, y, z = 0, 0, 0
    direction = 0  # 0=right, 1=up, 2=left, 3=down
    
    # Directions: right, up, left, down
    dx = [1, 0, -1, 0]
    dy = [0, 1, 0, -1]
    
    points.append([0.0, x, y, z])
    
    step_size = scale / np.sqrt(len(turns))
    
    for i, turn in enumerate(turns):
        if i < n_points - 1:
            # Move forward
            x += step_size * dx[direction]
            y += step_size * dy[direction]
            z += scale * 0.1 * np.sin(i * 0.2)  # Add 3D variation
            
            points.append([0.0, x, y, z])
            
            # Turn
            direction = (direction + turn) % 4
    
    return np.array(points[:n_points])


# Dictionary of available shapes
def create_swan_shape(n_points=70, scale=1.0):
    """Create a detailed 3D swan shape with neck, body, and wings."""
    # Swan neck (elegant S-curve)
    t_neck = np.linspace(0, 2*np.pi, n_points//3)
    neck_x = 2.0 + 0.8 * np.sin(t_neck)
    neck_y = 0.3 * np.sin(2*t_neck)
    neck_z = 1.5 + 0.6 * np.cos(t_neck)
    
    # Swan body (elliptical)
    t_body = np.linspace(0, 2*np.pi, n_points//3)
    body_x = 1.2 * np.cos(t_body)
    body_y = 0.8 * np.sin(t_body)
    body_z = 0.4 * np.sin(2*t_body) + 0.3
    
    # Swan wings (spread)
    t_wing = np.linspace(0, np.pi, n_points//6)
    wing_x = 0.5 * np.cos(t_wing)
    wing_y = 2.0 * np.sin(t_wing)
    wing_z = 0.6 + 0.3 * np.sin(2*t_wing)
    
    # Combine all parts
    all_x = np.concatenate([neck_x, body_x, wing_x, wing_x])
    all_y = np.concatenate([neck_y, body_y, wing_y, -wing_y])  # Mirror wings
    all_z = np.concatenate([neck_z, body_z, wing_z, wing_z])
    
    n_total = len(all_x)
    points = np.zeros((n_total, 4))
    points[:, 0] = 0  # time coordinate
    points[:, 1] = scale * all_x
    points[:, 2] = scale * all_y
    points[:, 3] = scale * all_z
    
    return points

def create_octopus_shape(n_points=100, scale=1.0):
    """Create a detailed 3D octopus with head and tentacles."""
    # Octopus head (bulbous)
    t_head = np.linspace(0, 2*np.pi, n_points//4)
    head_x = 0.8 * np.cos(t_head) * np.sin(t_head/2)
    head_y = 0.8 * np.sin(t_head) * np.sin(t_head/2)
    head_z = 1.2 * np.cos(t_head/2) + 0.5
    
    # Eight tentacles
    tentacles_x, tentacles_y, tentacles_z = [], [], []
    for i in range(8):
        angle_offset = i * np.pi / 4
        t_tent = np.linspace(0, 3*np.pi, n_points//12)
        
        # Spiraling tentacle
        radius = 0.3 * np.exp(-t_tent/6)
        tent_x = radius * np.cos(t_tent + angle_offset) + 1.5 * np.cos(angle_offset)
        tent_y = radius * np.sin(t_tent + angle_offset) + 1.5 * np.sin(angle_offset)
        tent_z = -0.5 - t_tent/4 + 0.1 * np.sin(5*t_tent)
        
        tentacles_x.extend(tent_x)
        tentacles_y.extend(tent_y)
        tentacles_z.extend(tent_z)
    
    # Combine all parts
    all_x = np.concatenate([head_x, tentacles_x])
    all_y = np.concatenate([head_y, tentacles_y])
    all_z = np.concatenate([head_z, tentacles_z])
    
    n_total = len(all_x)
    points = np.zeros((n_total, 4))
    points[:, 0] = 0  # time coordinate
    points[:, 1] = scale * all_x
    points[:, 2] = scale * all_y
    points[:, 3] = scale * all_z
    
    return points


AVAILABLE_SHAPES = {
    'butterfly': create_butterfly_shape,
    'fish': create_fish_shape,
    'flower': create_flower_shape,
    'shell': create_spiral_shell,
    'heart': create_heart_shape,
    'knot': create_trefoil_knot,
    'dragon': create_dragon_curve_3d,
    'swan': create_swan_shape,
    'octopus': create_octopus_shape,
}


def create_shape(shape_name: str, n_points: int = 50, scale: float = 1.0) -> np.ndarray:
    """
    Create a named shape.
    
    Args:
        shape_name: Name of the shape to create
        n_points: Number of points
        scale: Size scale
        
    Returns:
        Array of 4D spacetime points
    """
    if shape_name not in AVAILABLE_SHAPES:
        raise ValueError(f"Unknown shape: {shape_name}. Available: {list(AVAILABLE_SHAPES.keys())}")
    
    return AVAILABLE_SHAPES[shape_name](n_points, scale)


def get_available_shapes() -> List[str]:
    """Get list of available shape names."""
    return list(AVAILABLE_SHAPES.keys())


if __name__ == "__main__":
    print("Available 3D shapes:")
    for shape in get_available_shapes():
        print(f"  - {shape}")
    
    # Test creating a butterfly
    butterfly = create_butterfly_shape(30)
    print(f"\nCreated butterfly with {len(butterfly)} points")
    print(f"First few points: {butterfly[:3]}")
