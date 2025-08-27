"""
Visualization Tools for Conformal Group

This module provides interactive visualization tools for exploring
conformal transformations and the conformal group structure.
"""

import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from typing import List, Tuple, Optional, Dict, Any
import pandas as pd

try:
    from ..conformal import ConformalGroup
except ImportError:
    from conformal import ConformalGroup


class ConformalVisualizer:
    """
    Main class for visualizing conformal transformations and group structure.
    """
    
    def __init__(self, dimension: int = 4):
        """Initialize visualizer."""
        self.dim = dimension
        self.conformal_group = ConformalGroup(dimension)
        self.color_scheme = px.colors.qualitative.Set1
        
    def plot_spacetime_points(self, points: np.ndarray, 
                            transformations: Optional[List[np.ndarray]] = None,
                            labels: Optional[List[str]] = None,
                            title: str = "Spacetime Points") -> go.Figure:
        """
        Plot spacetime points in 3D (suppressing one spatial dimension).
        
        Args:
            points: Array of 4D spacetime points
            transformations: List of transformation matrices to apply
            labels: Labels for each transformation
            title: Plot title
            
        Returns:
            Plotly figure
        """
        fig = go.Figure()
        
        # Plot original points
        x_coords = points[:, 1]  # x spatial coordinate
        y_coords = points[:, 2]  # y spatial coordinate  
        z_coords = points[:, 3]  # z spatial coordinate
        
        fig.add_trace(go.Scatter3d(
            x=x_coords, y=y_coords, z=z_coords,
            mode='markers',
            marker=dict(size=8, color=self.color_scheme[0]),
            name='Original Points',
            hovertemplate='x: %{x}<br>y: %{y}<br>z: %{z}<extra></extra>'
        ))
        
        # Apply transformations and plot
        if transformations:
            for i, transform in enumerate(transformations):
                label = labels[i] if labels and i < len(labels) else f'Transform {i+1}'
                color = self.color_scheme[(i + 1) % len(self.color_scheme)]
                
                transformed_points = []
                for point in points:
                    try:
                        transformed = self.conformal_group.apply_to_point(point, transform)
                        transformed_points.append(transformed)
                    except ValueError:
                        # Skip points that go to infinity
                        continue
                
                if transformed_points:
                    transformed_points = np.array(transformed_points)
                    fig.add_trace(go.Scatter3d(
                        x=transformed_points[:, 1],
                        y=transformed_points[:, 2], 
                        z=transformed_points[:, 3],
                        mode='markers',
                        marker=dict(size=8, color=color),
                        name=label,
                        hovertemplate='x: %{x}<br>y: %{y}<br>z: %{z}<extra></extra>'
                    ))
        
        fig.update_layout(
            title=title,
            scene=dict(
                xaxis_title='X',
                yaxis_title='Y', 
                zaxis_title='Z',
                camera=dict(eye=dict(x=1.5, y=1.5, z=1.5))
            ),
            showlegend=True
        )
        
        return fig
    
    def plot_transformation_flow(self, point: np.ndarray, 
                               transformation_func,
                               parameter_range: np.ndarray,
                               parameter_name: str = "Parameter") -> go.Figure:
        """
        Plot the flow of a point under a parameterized transformation.
        
        Args:
            point: Starting 4D point
            transformation_func: Function that takes parameter and returns transformation matrix
            parameter_range: Array of parameter values
            parameter_name: Name of the parameter for labeling
            
        Returns:
            Plotly figure
        """
        trajectory = []
        
        for param in parameter_range:
            transform = transformation_func(param)
            try:
                transformed = self.conformal_group.apply_to_point(point, transform)
                trajectory.append(transformed)
            except ValueError:
                # Stop if point goes to infinity
                break
        
        if not trajectory:
            return go.Figure()
            
        trajectory = np.array(trajectory)
        
        fig = go.Figure()
        
        # Plot trajectory
        fig.add_trace(go.Scatter3d(
            x=trajectory[:, 1],
            y=trajectory[:, 2],
            z=trajectory[:, 3],
            mode='lines+markers',
            line=dict(width=4, color='blue'),
            marker=dict(size=4, color='red'),
            name=f'{parameter_name} Flow',
            hovertemplate='x: %{x}<br>y: %{y}<br>z: %{z}<extra></extra>'
        ))
        
        # Highlight start and end points
        fig.add_trace(go.Scatter3d(
            x=[trajectory[0, 1]], 
            y=[trajectory[0, 2]], 
            z=[trajectory[0, 3]],
            mode='markers',
            marker=dict(size=12, color='green', symbol='diamond'),
            name='Start',
            hovertemplate='Start: x=%{x}, y=%{y}, z=%{z}<extra></extra>'
        ))
        
        if len(trajectory) > 1:
            fig.add_trace(go.Scatter3d(
                x=[trajectory[-1, 1]], 
                y=[trajectory[-1, 2]], 
                z=[trajectory[-1, 3]],
                mode='markers',
                marker=dict(size=12, color='red', symbol='square'),
                name='End',
                hovertemplate='End: x=%{x}, y=%{y}, z=%{z}<extra></extra>'
            ))
        
        fig.update_layout(
            title=f"Transformation Flow: {parameter_name}",
            scene=dict(
                xaxis_title='X',
                yaxis_title='Y',
                zaxis_title='Z'
            )
        )
        
        return fig
    
    def plot_group_structure(self, generators: List[str], 
                           commutators: Dict[Tuple[str, str], str]) -> go.Figure:
        """
        Visualize the structure of the conformal algebra.
        
        Args:
            generators: List of generator names
            commutators: Dictionary mapping generator pairs to commutator results
            
        Returns:
            Plotly figure showing algebra structure
        """
        # Create a network graph representation
        import networkx as nx
        
        G = nx.Graph()
        
        # Add nodes for generators
        for gen in generators:
            G.add_node(gen)
            
        # Add edges for non-zero commutators
        for (gen1, gen2), result in commutators.items():
            if result != '0':  # Only show non-trivial commutators
                G.add_edge(gen1, gen2, weight=1)
        
        # Get layout
        pos = nx.spring_layout(G)
        
        # Create plotly figure
        edge_x = []
        edge_y = []
        for edge in G.edges():
            x0, y0 = pos[edge[0]]
            x1, y1 = pos[edge[1]]
            edge_x.extend([x0, x1, None])
            edge_y.extend([y0, y1, None])
        
        node_x = [pos[node][0] for node in G.nodes()]
        node_y = [pos[node][1] for node in G.nodes()]
        node_text = list(G.nodes())
        
        fig = go.Figure()
        
        # Add edges
        fig.add_trace(go.Scatter(
            x=edge_x, y=edge_y,
            mode='lines',
            line=dict(width=2, color='lightgray'),
            hoverinfo='none',
            showlegend=False
        ))
        
        # Add nodes
        fig.add_trace(go.Scatter(
            x=node_x, y=node_y,
            mode='markers+text',
            marker=dict(size=20, color='lightblue', line=dict(width=2, color='darkblue')),
            text=node_text,
            textposition="middle center",
            hovertemplate='Generator: %{text}<extra></extra>',
            showlegend=False
        ))
        
        fig.update_layout(
            title="Conformal Algebra Structure",
            showlegend=False,
            hovermode='closest',
            margin=dict(b=20,l=5,r=5,t=40),
            annotations=[ 
                dict(
                    text="Nodes represent generators, edges represent non-trivial commutators",
                    showarrow=False,
                    xref="paper", yref="paper",
                    x=0.005, y=-0.002,
                    xanchor='left', yanchor='bottom',
                    font=dict(color="#888888", size=12)
                )
            ],
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False)
        )
        
        return fig
    
    def create_interactive_dashboard(self) -> Dict[str, Any]:
        """
        Create components for an interactive dashboard.
        
        Returns:
            Dictionary containing dashboard components
        """
        # This would be used with Dash to create interactive controls
        return {
            'translation_sliders': {
                'x': {'min': -5, 'max': 5, 'step': 0.1, 'value': 0},
                'y': {'min': -5, 'max': 5, 'step': 0.1, 'value': 0},
                'z': {'min': -5, 'max': 5, 'step': 0.1, 'value': 0},
                't': {'min': -5, 'max': 5, 'step': 0.1, 'value': 0}
            },
            'rotation_sliders': {
                'xy': {'min': 0, 'max': 2*np.pi, 'step': 0.1, 'value': 0},
                'xz': {'min': 0, 'max': 2*np.pi, 'step': 0.1, 'value': 0},
                'yz': {'min': 0, 'max': 2*np.pi, 'step': 0.1, 'value': 0}
            },
            'dilation_slider': {'min': -2, 'max': 2, 'step': 0.1, 'value': 0},
            'special_conformal_sliders': {
                'x': {'min': -2, 'max': 2, 'step': 0.1, 'value': 0},
                'y': {'min': -2, 'max': 2, 'step': 0.1, 'value': 0}, 
                'z': {'min': -2, 'max': 2, 'step': 0.1, 'value': 0},
                't': {'min': -2, 'max': 2, 'step': 0.1, 'value': 0}
            }
        }


def create_test_points(n_points: int = 50, 
                      spatial_range: float = 2.0,
                      time_range: float = 1.0) -> np.ndarray:
    """
    Create a set of test points in spacetime.
    
    Args:
        n_points: Number of points to create
        spatial_range: Range for spatial coordinates
        time_range: Range for time coordinate
        
    Returns:
        Array of 4D spacetime points
    """
    points = []
    
    # Create a mix of different point distributions
    
    # Random points in a sphere
    for _ in range(n_points // 3):
        # Random point in ball
        r = spatial_range * np.random.random() ** (1/3)
        theta = 2 * np.pi * np.random.random()
        phi = np.arccos(2 * np.random.random() - 1)
        
        x = r * np.sin(phi) * np.cos(theta)
        y = r * np.sin(phi) * np.sin(theta)
        z = r * np.cos(phi)
        t = time_range * (2 * np.random.random() - 1)
        
        points.append([t, x, y, z])
    
    # Points on a light cone
    for _ in range(n_points // 3):
        r = spatial_range * np.random.random()
        theta = 2 * np.pi * np.random.random()
        phi = np.arccos(2 * np.random.random() - 1)
        
        x = r * np.sin(phi) * np.cos(theta)
        y = r * np.sin(phi) * np.sin(theta) 
        z = r * np.cos(phi)
        t = r  # Light-like separation
        
        points.append([t, x, y, z])
    
    # Grid points
    grid_size = int(np.ceil((n_points - len(points)) ** (1/3)))
    for i in range(grid_size):
        for j in range(grid_size):
            for k in range(grid_size):
                if len(points) >= n_points:
                    break
                    
                x = spatial_range * (2 * i / (grid_size - 1) - 1)
                y = spatial_range * (2 * j / (grid_size - 1) - 1)
                z = spatial_range * (2 * k / (grid_size - 1) - 1)
                t = 0
                
                points.append([t, x, y, z])
    
    return np.array(points[:n_points])
