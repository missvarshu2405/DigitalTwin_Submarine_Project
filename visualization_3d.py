"""
FILE 5: 3D VISUALIZATION
Interactive 3D submarine rendering with stress visualization
"""

import numpy as np
import plotly.graph_objects as go
import os

def create_3d_submarine(state, show_stress=True):
    """
    Create 3D submarine visualization with Plotly
    
    Args:
        state: Dictionary containing submarine state
        show_stress: Color hull based on stress level
    
    Returns:
        Plotly Figure object
    """
    
    # Submarine body (cylinder)
    theta = np.linspace(0, 2*np.pi, 50)
    z_body = np.linspace(0, 70, 50)
    Theta, Z = np.meshgrid(theta, z_body)
    
    radius = 3.5
    X_body = radius * np.cos(Theta)
    Y_body = radius * np.sin(Theta)
    
    # Color based on hull stress
    if show_stress:
        stress = state.get('hull_stress', 0)
        max_stress = 400
        color_intensity = min(stress / max_stress, 1.0)
        color = f'rgb({int(255*color_intensity)}, {int(255*(1-color_intensity))}, 50)'
    else:
        color = 'rgb(70, 130, 180)'  # Steel blue
    
    # Submarine hull
    submarine = go.Surface(
        x=X_body, y=Y_body, z=Z,
        colorscale=[[0, color], [1, color]],
        showscale=False,
        name='Hull',
        hovertemplate='Hull<br>Stress: %.1f MPa<extra></extra>' % stress
    )
    
    # Conning tower
    tower_z = np.linspace(30, 40, 20)
    tower_theta = np.linspace(0, 2*np.pi, 20)
    Tower_Theta, Tower_Z = np.meshgrid(tower_theta, tower_z)
    X_tower = 2 * np.cos(Tower_Theta)
    Y_tower = 5 + 2 * np.sin(Tower_Theta)
    
    tower = go.Surface(
        x=X_tower, y=Y_tower, z=Tower_Z,
        colorscale=[[0, 'rgb(50, 50, 50)'], [1, 'rgb(50, 50, 50)']],
        showscale=False,
        name='Tower'
    )
    
    # Propeller
    prop_theta = np.linspace(0, 2*np.pi, 30)
    prop_r = np.linspace(0, 3, 10)
    Prop_Theta, Prop_R = np.meshgrid(prop_theta, prop_r)
    X_prop = Prop_R * np.cos(Prop_Theta)
    Y_prop = Prop_R * np.sin(Prop_Theta)
    Z_prop = np.ones_like(X_prop) * 2
    
    propeller = go.Surface(
        x=X_prop, y=Y_prop, z=Z_prop,
        colorscale=[[0, 'rgb(100, 100, 100)'], [1, 'rgb(100, 100, 100)']],
        showscale=False,
        name='Propeller'
    )
    
    # Create figure
    fig = go.Figure(data=[submarine, tower, propeller])
    
    # Update layout
    depth = state.get('depth', 0)
    speed = state.get('speed', 0)
    stress = state.get('hull_stress', 0)
    
    fig.update_layout(
        title=f"🚢 Digital Twin Submarine<br>Depth: {depth:.1f}m | Speed: {speed:.1f}kts | Stress: {stress:.1f}MPa",
        scene=dict(
            xaxis=dict(range=[-5, 5], title='X (m)', backgroundcolor='rgb(10, 50, 100)'),
            yaxis=dict(range=[-5, 5], title='Y (m)', backgroundcolor='rgb(10, 50, 100)'),
            zaxis=dict(range=[0, 80], title='Length (m)', backgroundcolor='rgb(10, 50, 100)'),
            bgcolor='rgb(10, 50, 100)',  # Ocean blue
            camera=dict(eye=dict(x=1.5, y=1.5, z=0.5))
        ),
        width=900,
        height=600,
        showlegend=False,
        paper_bgcolor='rgb(230, 240, 255)'
    )
    
    return fig

def save_3d_visualization(state, filepath='outputs/submarine_3d.html'):
    """Save 3D visualization to HTML file"""
    fig = create_3d_submarine(state, show_stress=True)
    
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    fig.write_html(filepath)
    print(f"💾 3D visualization saved: {filepath}")
    
    return fig

def demo_3d_visualization():
    """Demo the 3D visualization"""
    import sys
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    try:
        from src.submarine_physics import SubmarinePhysics
    except:
        from submarine_physics import SubmarinePhysics
    
    print("="*70)
    print("🎨 3D SUBMARINE VISUALIZATION DEMO")
    print("="*70)
    
    # Create submarine and run for a bit
    sub = SubmarinePhysics()
    
    # Dive to depth
    for _ in range(50):
        sub.update(control_depth=200, control_speed=15, dt=1.0)
    
    state = sub.state
    
    print(f"\nSubmarine State:")
    print(f"  Depth: {state['depth']:.1f}m")
    print(f"  Speed: {state['speed']:.1f} knots")
    print(f"  Hull Stress: {state['hull_stress']:.1f} MPa")
    print(f"  Safety Score: {sub.get_safety_score():.1f}%")
    
    # Create visualization
    fig = create_3d_submarine(state, show_stress=True)
    
    # Save
    save_3d_visualization(state)
    
    # Show
    fig.show()
    
    print("\n✅ 3D Visualization Complete!")

if __name__ == "__main__":
    demo_3d_visualization()
