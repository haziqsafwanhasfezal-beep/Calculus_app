import streamlit as st
import numpy as np
import sympy as sp
import plotly.graph_objects as go

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Multivariable Calculus Explorer", layout="wide")

# --- APP TITLE & DESCRIPTION ---
st.title("🌊 Multivariable Calculus: Surfaces & Derivatives")
st.markdown("""
This application visualizes functions of two variables, $z = f(x, y)$, 
and calculates **partial derivatives** as rates of change.
""")

# --- SIDEBAR: USER INPUTS ---
st.sidebar.header("Configure Your Function")

# 1. Function Selection (Requirement 7: Built-in examples)
examples = {
    "Example 1: Paraboloid": "x**2 + y**2",
    "Example 2: Complex Mix": "x**2*y + exp(y)",
    "Custom Function": ""
}
selection = st.sidebar.selectbox("Select a Topic Example:", list(examples.keys()))

default_func = examples[selection] if selection != "Custom Function" else "sin(x)*cos(y)"
func_str = st.sidebar.text_input("Enter f(x, y):", value=default_func)

# 2. Sliders (Requirement 2: x and y sliders)
st.sidebar.subheader("Point of Interest (P)")
x0 = st.sidebar.slider("x value", -5.0, 5.0, 1.0)
y0 = st.sidebar.slider("y value", -5.0, 5.0, 1.0)

# --- MATHEMATICAL PROCESSING (Requirement 5: Compute Derivatives) ---
x, y = sp.symbols('x y')
try:
    # Convert string input to math expression
    expr = sp.sympify(func_str.replace('^', '**'))
    
    # Compute Partial Derivatives
    df_dx = sp.diff(expr, x)
    df_dy = sp.diff(expr, y)
    
    # Numerical evaluation at the slider point
    f_val = float(expr.subs({x: x0, y: y0}))
    df_dx_val = float(df_dx.subs({x: x0, y: y0}))
    df_dy_val = float(df_dy.subs({x: x0, y: y0}))
    
    # Create lambda for fast plotting
    f_num = sp.lambdify((x, y), expr, "numpy")
except Exception as e:
    st.error(f"Mathematical Error: {e}")
    st.stop()

# --- DISPLAY CALCULUS EXPLANATIONS (Requirement 6) ---
col_a, col_b = st.columns(2)
with col_a:
    st.subheader("Analysis at Point P")
    st.write(f"Function Value $f({x0}, {y0})$ = **{f_val:.4f}**")
    st.latex(rf"\frac{{\partial f}}{{\partial x}} = {sp.latex(df_dx)} = {df_dx_val:.4f}")
    st.info("The rate of change in the X direction (slope of the tangent line).")

with col_b:
    st.subheader("Derivatives")
    st.latex(rf"\frac{{\partial f}}{{\partial y}} = {sp.latex(df_dy)} = {df_dy_val:.4f}")
    st.info("The rate of change in the Y direction (slope of the tangent line).")

# --- VISUALIZATION (Requirements 3 & 4: 3D Surface & Contour) ---
st.divider()
tab1, tab2 = st.tabs(["3D Surface Plot", "2D Contour Map"])

# Data Grid
x_range = np.linspace(-5, 5, 50)
y_range = np.linspace(-5, 5, 50)
X, Y = np.meshgrid(x_range, y_range)
Z = f_num(X, Y)

with tab1:
    fig3d = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale='Viridis')])
    fig3d.add_trace(go.Scatter3d(x=[x0], y=[y0], z=[f_val], mode='markers', marker=dict(size=8, color='red')))
    fig3d.update_layout(title="3D Visualization of $f(x,y)$")
    st.plotly_chart(fig3d, use_container_width=True)

with tab2:
    fig_contour = go.Figure(data=go.Contour(z=Z, x=x_range, y=y_range, colorscale='Plasma'))
    fig_contour.add_trace(go.Scatter(x=[x0], y=[y0], mode='markers', marker=dict(size=12, color='white', symbol='x')))
    fig_contour.update_layout(title="Contour Map (Level Curves)")
    st.plotly_chart(fig_contour, use_container_width=True)
