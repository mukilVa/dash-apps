from dash import Dash, dcc, html, Input, Output
import plotly.graph_objects as go
import pathlib
DATA = {
    "EU":     [242, 240, 238, 130, 128, 122, 120, 121, 224, 229, 235, 239],
    "non-EU": [139, 137, 135, 127, 80, 70, 60, 65, 122, 126, 132, 136],
}
months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
def make_fig(region="EU"):
    fig = go.Figure(go.Bar(x=months, y=DATA[region], marker_line_width=0))
    fig.update_layout(title=f"TCO₂e per Month ({region})",
                      yaxis_title="t CO₂e",
                      template="plotly_dark")
    return fig
ASSETS_PATH = pathlib.Path(__file__).parent / "assets"
app = Dash(__name__, assets_folder=str(ASSETS_PATH))

app.layout = html.Div(
    className="page",
    children=[
        html.Img(src="/assets/logo.png", className="logo"),
        html.Div(className="card", children=[
            html.H1("Level 4 Dashboard"),
            html.Div(style={"display": "flex", "gap": "1rem"}, children=[
                dcc.Dropdown(
                    id="region",
                    options=[{"label": r, "value": r} for r in DATA],
                    value="EU",
                    clearable=False,
                    style={"width": "150px"}
                ),
                dcc.Graph(id="bar", style={"height": "500px"})
            ])
        ])
    ]
)
@app.callback(Output("bar", "figure"),
              Input("region", "value"))
def update_chart(region):
    return make_fig(region)

if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=8050)
