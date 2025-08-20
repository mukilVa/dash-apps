# app_dragdrop.py - Drag-and-Drop Dashboard with User Profile and Layout Save/Load
import dash
from dash import html, dcc, Input, Output, State, no_update
import plotly.graph_objs as go
import json
import os

# Simple user profile/settings panel
def UserProfile():
    return html.Div([
        html.Img(src="/assets/logo.png", style={"width": "60px", "borderRadius": "50%", "marginBottom": "1rem"}),
        html.H3("Welcome, User!", style={"margin": 0}),
        html.P("user@email.com", style={"color": "#888", "margin": 0}),
        html.Button("Edit Profile", id="edit-profile-btn", style={"marginTop": "1rem", "borderRadius": "1rem", "background": "#2d3e50", "color": "#fff", "border": "none", "padding": "0.5rem 1.5rem"})
    ], style={"background": "#fff", "borderRadius": "1rem", "boxShadow": "0 2px 8px #e0e0e0", "padding": "2rem 1rem", "textAlign": "center"})

# Example widgets
def Widget(widget_id, title, figure):
    return html.Div([
        html.H4(title, style={"marginBottom": "0.5rem"}),
        dcc.Graph(figure=figure, config={"displayModeBar": False})
    ], id=widget_id, draggable="true", style={
        "background": "#fff", "borderRadius": "1rem", "boxShadow": "0 2px 8px #e0e0e0", "padding": "1rem", "marginBottom": "2vh", "cursor": "grab"
    })

# Example widget figures
fig1 = go.Figure(go.Indicator(mode="number+delta", value=1234, delta={"reference": 1200}, title={"text": "KPI 1"}))
fig2 = go.Figure(go.Bar(x=["A", "B", "C"], y=[10, 20, 15]))
fig3 = go.Figure(go.Pie(labels=["X", "Y", "Z"], values=[30, 50, 20]))
fig4 = go.Figure(go.Scatter(x=[1,2,3], y=[4,1,2], mode="lines+markers"))

widget_defs = [
    {"id": "widget-1", "title": "KPI Widget", "figure": fig1},
    {"id": "widget-2", "title": "Bar Chart", "figure": fig2},
    {"id": "widget-3", "title": "Pie Chart", "figure": fig3},
    {"id": "widget-4", "title": "Line Chart", "figure": fig4},
]

# Navbar
def Navbar():
    return html.Nav([
        html.Div("Drag-and-Drop Dashboard", style={
            "fontWeight": "bold", "fontSize": "2rem", "color": "#fff"
        })
    ], style={
        "background": "#2d3e50", "padding": "1rem 2rem", "borderRadius": "1rem 1rem 0 0", "marginBottom": "2vh"
    })

# App layout
app = dash.Dash(__name__)
app.title = "Drag-and-Drop Dashboard"

# Initial widget order
default_order = [w["id"] for w in widget_defs]

app.layout = html.Div([
    Navbar(),
    html.Div([
        html.Div([
            UserProfile(),
            html.Button("Save Layout", id="save-layout-btn", style={"marginTop": "2vh", "width": "100%", "borderRadius": "1rem", "background": "#2d3e50", "color": "#fff", "border": "none", "padding": "0.5rem 1.5rem"}),
            html.Button("Load Layout", id="load-layout-btn", style={"marginTop": "1vh", "width": "100%", "borderRadius": "1rem", "background": "#7FDBFF", "color": "#2d3e50", "border": "none", "padding": "0.5rem 1.5rem"}),
            html.Div(id="save-load-status", style={"marginTop": "1vh", "color": "#888"})
        ], style={"width": "20vw", "display": "inline-block", "verticalAlign": "top", "marginRight": "2vw"}),
        html.Div([
            html.Div([
                html.Div([
                    Widget(w["id"], w["title"], w["figure"]) for w in widget_defs
                ], id="widget-container", style={"minHeight": "60vh"})
            ], id="drop-area", style={"background": "#f8fafc", "borderRadius": "1rem", "boxShadow": "0 2px 16px #e0e0e0", "padding": "2vw"})
        ], style={"width": "75vw", "display": "inline-block", "verticalAlign": "top"}),
    ], style={"display": "flex", "gap": "2vw", "justifyContent": "center"}),
    dcc.Store(id="widget-order", data=default_order)
], style={"minHeight": "100vh", "background": "#e9ecef"})

# Drag-and-drop logic (JS required for real drag-and-drop, here we simulate with up/down buttons for demo)
# For a real app, use dash-draggable or dash-sortable-components, or custom JS.

@app.callback(
    Output("widget-container", "children"),
    Input("widget-order", "data")
)
def update_widget_order(order):
    id_to_widget = {w["id"]: Widget(w["id"], w["title"], w["figure"]) for w in widget_defs}
    return [id_to_widget[w_id] for w_id in order]

# Combine save/load layout callbacks to avoid duplicate outputs
@app.callback(
    Output("widget-order", "data"),
    Output("save-load-status", "children"),
    Input("save-layout-btn", "n_clicks"),
    Input("load-layout-btn", "n_clicks"),
    State("widget-order", "data"),
    prevent_initial_call=True
)
def save_or_load_layout(save_clicks, load_clicks, order):
    from dash import callback_context
    ctx = callback_context
    if not ctx.triggered:
        return no_update, no_update
    button_id = ctx.triggered[0]["prop_id"].split(".")[0]
    if button_id == "save-layout-btn":
        with open("widget_layout.json", "w") as f:
            json.dump(order, f)
        return no_update, "Layout saved!"
    elif button_id == "load-layout-btn":
        if os.path.exists("widget_layout.json"):
            with open("widget_layout.json", "r") as f:
                loaded_order = json.load(f)
            return loaded_order, "Layout loaded!"
        return no_update, "No saved layout found."
    return no_update, no_update

if __name__ == "__main__":
    app.run(debug=True, port=5003)
