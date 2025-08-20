from dash import Dash, dcc, html, Input, Output
import plotly.graph_objects as go
import pathlib
import webbrowser
import threading

DATA = {
    "EU":     [0, 0, 0.1275, 0, 0, 0, 0, 0, 0, 0, 0.0319, 0],
    "non-EU": [224432, 116647, 99687, 66743, 51683, 64657, 69021, 76898, 82273, 82117, 167403, 150490],
}
months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

aircraft_types = ["777-200", "777-300", "787-9", "787-10", "A320", "A321", "A330-200", "A330-300", "A380-800"]
AIRCRAFT_DATA = {
    "EU":     [0.1593, 0, 0, 0, 0, 0, 0, 0, 0],
    "non-EU": [56283, 280165, 180448, 25728, 114112, 56947, 197798, 5684, 337890],
}

def make_fig(region="EU"):
    fig = go.Figure(go.Bar(x=months, y=DATA[region], marker_line_width=0))
    fig.update_layout(title=f"TCO₂e per Month ({region})",
                      yaxis_title="t CO₂e",
                      template="plotly_dark")
    return fig

def make_aircraft_fig(region="EU"):
    fig = go.Figure(go.Bar(x=aircraft_types, y=AIRCRAFT_DATA[region], marker_line_width=0))
    fig.update_layout(title=f"Contrails by Aircraft Type ({region})",
                      yaxis_title="t CO₂e",
                      template="plotly_dark")
    return fig

ASSETS_PATH = pathlib.Path(__file__).parent / "assets"
app = Dash(__name__, assets_folder=str(ASSETS_PATH))

app.layout = html.Div(
    className="page",
    style={"width": "100%"},  # Added style for full width
    children=[
        html.Img(src="/assets/Etihad Airways.png", className="logo"),
        html.Div(className="card", style={"width": "90%", "margin": "0 auto"}, children=[ # Set card width to 90% and centered
            html.H1("SATAVIA Non-CO2 MRV Dashboard"),
            html.Div(style={"display": "flex", "gap": "1rem"}, children=[
                dcc.Dropdown(
                    id="region",
                    options=[{"label": r, "value": r} for r in DATA],
                    value="EU",
                    clearable=False,
                    style={"width": "150px"}
                ),
                dcc.Graph(id="bar", style={"flex": "1", "height": "500px"}),
                dcc.Graph(id="aircraft_bar", style={"flex": "1", "height": "500px"})
            ]),
            # ADDED HTML Tables below
            html.Div(style={"display": "flex", "gap": "1rem", "marginTop": "1rem"}, children=[
                html.Div(style={"flex": "1"}, children=[
                    html.H4("TOP 5 HIGHEST IMPACT ROUTES (ALL FLIGHTS)"),
                    html.Table([
                        html.Thead(html.Tr([
                            html.Th("Flight route"), html.Th("Number of Flights"), html.Th("Contrails TCO2e"), html.Th("% of Total TCO2e")
                        ])),
                        html.Tbody([
                            html.Tr([html.Td("AUH-SYD"), html.Td("1815"), html.Td("127620"), html.Td("10.46%")]),
                            html.Tr([html.Td("AUH-JFK"), html.Td("843"), html.Td("117976"), html.Td("9.67%")]),
                            html.Tr([html.Td("AUH-CGK"), html.Td("1582"), html.Td("109257"), html.Td("8.96%")]),
                            html.Tr([html.Td("AUH-LHR"), html.Td("2757"), html.Td("78907"), html.Td("6.47%")]),
                            html.Tr([html.Td("AUH-LAX"), html.Td("467"), html.Td("71218"), html.Td("5.84%")])
                        ])
                    ])
                ]),
                html.Div(style={"flex": "1"}, children=[
                    html.H4("TOP 5 HIGHEST IMPACT ROUTES (INTRA-EU)"),
                    html.Table([
                        html.Thead(html.Tr([
                            html.Th("Flight route"), html.Th("Number of Flights"), html.Th("Contrails TCO2e"), html.Th("% of Total TCO2e")
                        ])),
                        html.Tbody([
                            html.Tr([html.Td("AMS-SNN"), html.Td("1"), html.Td("0.1275"), html.Td("79.99%")]),
                            html.Tr([html.Td("BRU-MXP"), html.Td("1"), html.Td("0.0319"), html.Td("20.01%")])
                        ])
                    ])
                ])
            ])
        ])
    ]
)
@app.callback(Output("bar", "figure"),
              Input("region", "value"))
def update_chart(region):
    return make_fig(region)

@app.callback(Output("aircraft_bar", "figure"),
              Input("region", "value"))
def update_aircraft_chart(region):
    return make_aircraft_fig(region)

if __name__ == "__main__":
    def open_browser():
        webbrowser.open_new("http://127.0.0.1:8050/")
    threading.Timer(1, open_browser).start()
    app.run(debug=False, host="127.0.0.1", port=8050)
    
#run python .\app_mrv_exe.py to launch the app to localhost on your browser
#run pyinstaller .\app_mrv_exe.spec in the terminal to create the exe file


