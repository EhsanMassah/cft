"""
Conformal Group Mathematics

This module provides mathematical tools for working with the conformal group SO(4,2)
including group elements, transformations, and algebraic operations.
"""

import numpy as np
from typing import Tuple, List, Optional, Union
import sympy as sp


class ConformalGroup:
    """
    Representation of the conformal group SO(4,2) in 4D spacetime.
    
    The conformal group consists of:
    - Translations (P_μ)
    - Rotations/Lorentz transformations (M_μν) 
    - Dilations (D)
    - Special conformal transformations (K_μ)
    """
    
    def __init__(self, dimension: int = 4):
        """Initialize conformal group for given spacetime dimension."""
        self.dim = dimension
        self.metric = self._create_minkowski_metric()
        
    def _create_minkowski_metric(self) -> np.ndarray:
        """Create Minkowski metric tensor."""
        metric = np.zeros((self.dim, self.dim))
        metric[0, 0] = -1  # Time component
        for i in range(1, self.dim):
            metric[i, i] = 1  # Space components
        return metric
    
    def translation(self, a: np.ndarray) -> np.ndarray:
        """
        Create translation transformation matrix.
        
        Args:
            a: Translation 4-vector
            
        Returns:
            6x6 transformation matrix in embedding space
        """
        if len(a) != self.dim:
            raise ValueError(f"Translation vector must be {self.dim}-dimensional")
            
        # Create 6x6 matrix for SO(4,2) embedding
        T = np.eye(self.dim + 2)
        
        # Translation generators in embedding coordinates
        for mu in range(self.dim):
            T[mu + 1, self.dim + 1] = a[mu]
            T[self.dim + 1, mu + 1] = a[mu]
            
        return T
    
    def rotation(self, theta: float, plane: Tuple[int, int]) -> np.ndarray:
        """
        Create rotation transformation matrix.
        
        Args:
            theta: Rotation angle
            plane: Tuple (i,j) specifying rotation plane
            
        Returns:
            6x6 transformation matrix
        """
        i, j = plane
        if i >= self.dim or j >= self.dim or i < 0 or j < 0:
            raise ValueError("Rotation plane indices out of bounds")
            
        R = np.eye(self.dim + 2)
        R[i + 1, i + 1] = np.cos(theta)
        R[j + 1, j + 1] = np.cos(theta)
        R[i + 1, j + 1] = -np.sin(theta) * np.sqrt(self.metric[i, i] * self.metric[j, j])
        R[j + 1, i + 1] = np.sin(theta) * np.sqrt(self.metric[i, i] * self.metric[j, j])
        
        return R
    
    def dilation(self, lambda_param: float) -> np.ndarray:
        """
        Create dilation (scale) transformation matrix.
        
        Args:
            lambda_param: Dilation parameter
            
        Returns:
            6x6 transformation matrix
        """
        D = np.eye(self.dim + 2)
        
        # Scale spacetime coordinates
        for mu in range(1, self.dim + 1):
            D[mu, mu] = np.exp(lambda_param)
            
        # Compensating factors for embedding coordinates
        D[0, 0] = np.exp(-lambda_param)
        D[self.dim + 1, self.dim + 1] = np.exp(-lambda_param)
        
        return D
    
    def special_conformal(self, b: np.ndarray) -> np.ndarray:
        """
        Create special conformal transformation matrix.
        
        Args:
            b: Special conformal 4-vector
            
        Returns:
            6x6 transformation matrix
        """
        if len(b) != self.dim:
            raise ValueError(f"Special conformal vector must be {self.dim}-dimensional")
            
        K = np.eye(self.dim + 2)
        
        # Special conformal generators
        for mu in range(self.dim):
            K[0, mu + 1] = b[mu] * self.metric[mu, mu]
            K[mu + 1, 0] = b[mu] * self.metric[mu, mu]
            
        return K
    
    def compose_transformations(self, *transforms: np.ndarray) -> np.ndarray:
        """Compose multiple conformal transformations."""
        result = np.eye(self.dim + 2)
        for T in transforms:
            result = result @ T
        return result
    
    def apply_to_point(self, point: np.ndarray, transformation: np.ndarray) -> np.ndarray:
        """
        Apply conformal transformation to a spacetime point.
        
        Args:
            point: 4D spacetime coordinates
            transformation: 6x6 transformation matrix
            
        Returns:
            Transformed 4D coordinates
        """
        if len(point) != self.dim:
            raise ValueError(f"Point must be {self.dim}-dimensional")
            
        # Embed point in 6D conformal space
        embedded = np.zeros(self.dim + 2)
        embedded[1:self.dim + 1] = point
        
        # Calculate embedding coordinates
        x_squared = np.sum(point * point * np.diag(self.metric))
        embedded[0] = (1 + x_squared) / 2
        embedded[self.dim + 1] = (1 - x_squared) / 2
        
        # Apply transformation
        transformed = transformation @ embedded
        
        # Project back to 4D
        if np.abs(transformed[0] + transformed[self.dim + 1]) < 1e-10:
            raise ValueError("Point at infinity after transformation")
            
        scale = 1 / (transformed[0] + transformed[self.dim + 1])
        result = scale * transformed[1:self.dim + 1]
        
        return result


class ConformalAlgebra:
    """
    Conformal algebra calculations and commutation relations.
    """
    
    def __init__(self, dimension: int = 4):
        self.dim = dimension
        self.generators = self._create_generators()
    
    def _create_generators(self) -> dict:
        """Create symbolic generators for the conformal algebra."""
        generators = {}
        
        # Translation generators P_μ
        for mu in range(self.dim):
            generators[f'P_{mu}'] = sp.Symbol(f'P_{mu}')
            
        # Rotation generators M_μν  
        for mu in range(self.dim):
            for nu in range(mu + 1, self.dim):
                generators[f'M_{mu}{nu}'] = sp.Symbol(f'M_{mu}{nu}')
                
        # Dilation generator D
        generators['D'] = sp.Symbol('D')
        
        # Special conformal generators K_μ
        for mu in range(self.dim):
            generators[f'K_{mu}'] = sp.Symbol(f'K_{mu}')
            
        return generators
    
    def commutator(self, gen1: str, gen2: str) -> sp.Expr:
        """Calculate commutation relation between generators."""
        # This is a simplified version - full implementation would include
        # all conformal algebra commutation relations
        return sp.Symbol(f'[{gen1}, {gen2}]')


def create_parameter_space(n_points: int = 100) -> dict:
    """
    Create parameter space for exploring conformal transformations.
    
    Args:
        n_points: Number of points in parameter grid
        
    Returns:
        Dictionary of parameter arrays
    """
    return {
        'translations': np.linspace(-2, 2, n_points),
        'rotations': np.linspace(0, 2*np.pi, n_points),
        'dilations': np.linspace(-1, 1, n_points),
        'special_conformal': np.linspace(-1, 1, n_points)
    }
