# app.py  – Level 2
from dash import Dash, dcc, html
import plotly.graph_objects as go

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
tco2e  = [242, 240, 238, 130, 128, 122, 120, 121, 224, 229, 235, 239]

fig = go.Figure(go.Bar(x=months, y=tco2e,
                       marker_line_width=0))
fig.update_layout(title="Contrails TCO₂e per Month",
                  yaxis_title="t CO₂e (thousands)")   

app = Dash(__name__)
app.layout = html.Div(
    children=[
        html.H1("Level 2 - Dashboard"),
        dcc.Graph(figure=fig)
    ]
)

if __name__ == "__main__":
    app.run(debug=True)
