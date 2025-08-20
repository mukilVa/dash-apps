# app.py  – Level 3
from dash import Dash, dcc, html
import plotly.graph_objects as go
import pathlib

# ---- Fake data unchanged ----
months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
tco2e  = [242, 240, 238, 130, 128, 122, 120, 121, 224, 229, 235, 239]

fig = go.Figure(go.Bar(x=months, y=tco2e, marker_line_width=0))
fig.update_layout(title="Contrails TCO₂e per Month",
                  yaxis_title="t CO₂e (thousands)",
                  template="plotly_dark")

# ---- Dash app ----
ASSETS_PATH = pathlib.Path(__file__).parent / "assets"
ASSETS_PATH.mkdir(exist_ok=True)

app = Dash(__name__, assets_folder=str(ASSETS_PATH))

app.layout = html.Div(
    className="page",
    children=[
        html.Img(src="/assets/logo.png", className="logo"),
        html.Div(className="card", children=[
            html.H1("Level 3 Dashboard"),
            dcc.Graph(figure=fig)
        ])
    ]
)

if __name__ == "__main__":
    app.run_server(debug=True)
