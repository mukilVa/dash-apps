from dash import Dash, dcc, html, Input, Output, State
import plotly.graph_objects as go
import pathlib
import requests
from functools import lru_cache

# Create a session for connection pooling
session = requests.Session()
session.headers.update({'Connection': 'keep-alive'})

months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

API_URL = "http://127.0.0.1:5001/data/"

# Helper to fetch data from API
@lru_cache(maxsize=10)
def fetch_data(scenario):
    try:
        resp = session.get(API_URL + scenario, timeout=2)
        if resp.status_code == 200:
            return resp.json()
    except Exception as e:
        print(f"API Error: {e}")  # For debugging
        pass
    return {"EU": [0]*12, "non-EU": [0]*12}

def make_fig(data, region="EU"):
    fig = go.Figure(go.Bar(x=months, y=data[region], marker_line_width=0))
    fig.update_layout(title=f"TCO₂e per Month ({region})",
                      yaxis_title="t CO₂e",
                      template="plotly_dark")
    return fig

ASSETS_PATH = pathlib.Path(__file__).parent / "assets"
app = Dash(__name__, assets_folder=str(ASSETS_PATH))

SCENARIOS = ["scenario 1", "scenario 2", "scenario 3"]

app.layout = html.Div(
    className="page",
    children=[
        html.Img(src="/assets/logo.png", className="logo"),
        html.Div(className="card", children=[
            html.H1("Level 5 Dashboard"),
            html.Div([
                html.Div(style={"display": "flex", "gap": "1rem"}, children=[
                    dcc.Dropdown(
                        id="scenario",
                        options=[{"label": s.title(), "value": s} for s in SCENARIOS],
                        value="scenario 1",
                        clearable=False,
                        style={"width": "150px"}
                    ),
                    dcc.Dropdown(
                        id="region",
                        options=[{"label": r, "value": r} for r in ["EU", "non-EU"]],
                        value="EU",
                        clearable=False,
                        style={"width": "150px"}
                    )
                ]),
                dcc.Graph(id="bar", style={"height": "500px"})
            ])
        ])
    ]
)

@app.callback(
    Output("bar", "figure"),
    Input("scenario", "value"),
    Input("region", "value")
)
def update_chart(scenario, region):
    data = fetch_data(scenario)
    return make_fig(data, region)

if __name__ == "__main__":
    app.run_server(debug=True)
