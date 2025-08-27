"""
Test script to verify the CFT workspace setup
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test that all modules can be imported."""
    print("Testing imports...")
    
    try:
        import numpy as np
        print("✅ NumPy imported")
    except ImportError as e:
        print(f"❌ NumPy import failed: {e}")
        return False
    
    try:
        import plotly.graph_objects as go
        print("✅ Plotly imported")
    except ImportError as e:
        print(f"❌ Plotly import failed: {e}")
        return False
        
    try:
        from conformal import ConformalGroup
        print("✅ ConformalGroup imported")
    except ImportError as e:
        print(f"❌ ConformalGroup import failed: {e}")
        return False
        
    try:
        from visualization import ConformalVisualizer
        print("✅ ConformalVisualizer imported")
    except ImportError as e:
        print(f"❌ ConformalVisualizer import failed: {e}")
        return False
        
    try:
        from utils import generate_conformal_orbit
        print("✅ Utils imported")
    except ImportError as e:
        print(f"❌ Utils import failed: {e}")
        return False
    
    return True

def test_basic_functionality():
    """Test basic functionality of the conformal group."""
    print("\nTesting basic functionality...")
    
    try:
        from conformal import ConformalGroup
        from visualization import create_test_points
        
        # Initialize conformal group
        cg = ConformalGroup(dimension=4)
        print("✅ ConformalGroup initialized")
        
        # Create test points
        points = create_test_points(n_points=5)
        print(f"✅ Created {len(points)} test points")
        
        # Create a simple transformation
        import numpy as np
        translation = np.array([0.1, 0.2, 0.0, 0.0])
        T = cg.translation(translation)
        print(f"✅ Translation matrix created: {T.shape}")
        
        # Apply transformation
        test_point = np.array([0.0, 1.0, 0.0, 0.0])
        transformed = cg.apply_to_point(test_point, T)
        print(f"✅ Point transformed: {test_point} → {transformed}")
        
        return True
        
    except Exception as e:
        print(f"❌ Basic functionality test failed: {e}")
        return False

def test_visualization():
    """Test basic visualization functionality."""
    print("\nTesting visualization...")
    
    try:
        from visualization import ConformalVisualizer, create_test_points
        from conformal import ConformalGroup
        import numpy as np
        
        # Initialize
        viz = ConformalVisualizer(dimension=4)
        cg = ConformalGroup(dimension=4)
        
        # Create test data
        points = create_test_points(n_points=8, spatial_range=1.0)
        T = cg.translation(np.array([0.5, 0.0, 0.0, 0.0]))
        
        # Create visualization (don't show it in test)
        fig = viz.plot_spacetime_points(
            points,
            transformations=[T],
            labels=["Test Transform"],
            title="Test Visualization"
        )
        
        print("✅ Visualization created successfully")
        return True
        
    except Exception as e:
        print(f"❌ Visualization test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🚀 CFT Workspace Setup Test")
    print("=" * 40)
    
    success = True
    
    # Test imports
    if not test_imports():
        success = False
    
    # Test basic functionality
    if not test_basic_functionality():
        success = False
        
    # Test visualization
    if not test_visualization():
        success = False
    
    print("\n" + "=" * 40)
    if success:
        print("🎉 All tests passed! The workspace is ready.")
        print("\nNext steps:")
        print("1. Open Jupyter Lab: jupyter lab")
        print("2. Navigate to notebooks/conformal_group_basics.ipynb")
        print("3. Start exploring the conformal group!")
    else:
        print("❌ Some tests failed. Check the error messages above.")
        print("Make sure all dependencies are installed:")
        print("pip install -r requirements.txt")

if __name__ == "__main__":
    main()
