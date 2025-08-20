# app_aviation.py - Minimalist Aviation Operations Dashboard (Multipage)
import dash
from dash import html, dcc, Input, Output, State, callback, no_update, Dash
import plotly.graph_objs as go
import pandas as pd
from datetime import datetime, timedelta
from dash import callback_context

# Sample data for KPIs and trends (Aviation themed)
kpi_data = [
    {"label": "Flights Today", "value": 128, "trend": "up"},
    {"label": "On-Time %", "value": 92, "trend": "up"},
    {"label": "Avg. Delay (min)", "value": 7, "trend": "down"},
]

# Sample detailed report data (Aviation themed)
dates = pd.date_range(datetime.today() - timedelta(days=10), periods=11).strftime('%Y-%m-%d')
scores = [90, 91, 89, 92, 93, 94, 92, 91, 93, 95, 92]  # On-Time % over time

# Navbar (Aviation themed)
navbar = html.Nav([
    html.Div("Aviation Operations Dashboard", style={
        "fontWeight": "bold", "fontSize": "2rem", "color": "#fff"
    })
], style={
    "background": "#2d3e50", "padding": "1rem 2rem", "borderRadius": "1rem 1rem 0 0", "marginBottom": "2vh"
})

# KPI cards with trend arrows
def KPICards():
    arrow = {"up": "\u2191", "down": "\u2193"}
    color = {"up": "#2ecc40", "down": "#ff4136"}
    return html.Div([
        html.Div([
            html.H4(kpi["label"], style={"color": "#888", "marginBottom": "0.5rem"}),
            html.Div([
                html.H2(str(kpi["value"]), style={"margin": 0, "display": "inline-block"}),
                html.Span(f" {arrow[kpi['trend']]} ", style={"color": color[kpi["trend"]], "fontSize": "2rem", "verticalAlign": "middle"})
            ])
        ], style={"background": "#fff", "borderRadius": "1rem", "boxShadow": "0 2px 8px #e0e0e0", "padding": "1rem 2rem", "textAlign": "center", "minWidth": "180px"})
        for kpi in kpi_data
    ], style={"display": "flex", "gap": "2vw", "marginBottom": "2vh", "justifyContent": "center"})

# Quick links (multipage navigation)
quick_links = html.Div([
    dcc.Link("Overview", href="/", style={"marginRight": "2vw", "fontWeight": "bold"}),
    dcc.Link("Detailed Report", href="/report", style={"marginRight": "2vw", "fontWeight": "bold"}),
    dcc.Link("Progress Tracker", href="/progress", style={"fontWeight": "bold"})
], style={"textAlign": "center", "marginBottom": "2vh"})

# Overview page layout (Aviation themed)
def overview_layout(selected_course="Route A", mode="domestic", progress=50):
    mode_labels = {"domestic": "Domestic", "international": "International"}
    mode_colors = {"domestic": "#0074D9", "international": "#FF851B"}
    return html.Div([
        KPICards(),
        quick_links,
        html.Div([
            html.Label("Select Route:"),
            dcc.Dropdown(
                id="course-dropdown",
                options=[{"label": f"Route {chr(65+i)}", "value": f"Route {chr(65+i)}"} for i in range(5)],
                value=selected_course,
                style={"width": "200px", "marginBottom": "2vh"},
                persistence=True,
                persistence_type="session"
            ),
            html.Label("Flight Type:"),
            dcc.RadioItems(
                id="mode-radio",
                options=[{"label": "Domestic", "value": "domestic"}, {"label": "International", "value": "international"}],
                value=mode,
                inline=True,
                style={"marginBottom": "2vh"},
                persistence=True,
                persistence_type="session"
            ),
            html.Label("Route Completion %:"),
            html.Div([
                dcc.Slider(
                    id="progress-slider",
                    min=0, max=100, step=1, value=progress,
                    marks={i: f"{i}%" for i in range(0, 101, 20)},
                    tooltip={"placement": "bottom", "always_visible": False},
                    persistence=True,
                    persistence_type="session"
                )
            ], style={"width": "60%", "marginBottom": "2vh"}),
            html.Hr(),
            html.Div([
                html.H4(f"{selected_course} - Route Summary", style={"marginBottom": "1vh"}),
                html.Div([
                    html.Span(f"Type: {mode_labels[mode]}", style={
                        "background": mode_colors[mode],
                        "color": "#fff",
                        "borderRadius": "1rem",
                        "padding": "0.3rem 1rem",
                        "marginRight": "1vw",
                        "fontWeight": "bold"
                    }),
                    html.Span(f"Completion: {progress}%", style={"fontWeight": "bold"})
                ]),
                dcc.Graph(
                    figure=go.Figure([
                        go.Pie(
                            labels=["Completed", "Remaining"],
                            values=[progress, 100-progress],
                            hole=0.6,
                            marker_colors=["#2ecc40", "#e0e0e0"]
                        )
                    ]),
                    config={"displayModeBar": False},
                    style={"width": "100%", "height": "450px", "margin": "2vh auto 0 auto"}
                )
            ], style={"marginTop": "2vh", "textAlign": "center"})
        ], style={"background": "#fff", "borderRadius": "1rem", "boxShadow": "0 2px 8px #e0e0e0", "padding": "2vw", "margin": "auto", "width": "60vw"})
    ])

# Detailed report page layout
def report_layout():
    fig = go.Figure([
        go.Scatter(x=dates, y=scores, mode="lines+markers", name="Avg. Score", line_shape="spline", marker=dict(size=7, color="#2d3e50"))
    ])
    fig.update_layout(title="Average Score Over Time", margin=dict(l=30, r=30, t=40, b=30),
                     paper_bgcolor="#f8fafc", plot_bgcolor="#f8fafc", font=dict(family="Segoe UI, sans-serif", size=14))
    return html.Div([
        KPICards(),
        quick_links,
        dcc.Graph(figure=fig, style={"borderRadius": "1rem", "boxShadow": "0 2px 8px #e0e0e0", "background": "#fff", "padding": "1rem", "margin": "auto", "width": "60vw"})
    ])

# Progress tracker page layout (Aviation themed)
def progress_layout(selected_learner="Flight 101", status="on_time", progress=30):
    status_colors = {
        "on_time": "#2ecc40",
        "delayed": "#ffdc00",
        "cancelled": "#ff4136"
    }
    status_labels = {
        "on_time": "On Time",
        "delayed": "Delayed",
        "cancelled": "Cancelled"
    }
    return html.Div([
        KPICards(),
        quick_links,
        html.Div([
            html.Label("Select Flight:"),
            dcc.Dropdown(
                id="learner-dropdown",
                options=[{"label": f"Flight {100+i}", "value": f"Flight {100+i}"} for i in range(3)],
                value=selected_learner,
                style={"width": "200px", "marginBottom": "2vh"},
                persistence=True,
                persistence_type="session"
            ),
            html.Label("Flight Status:"),
            dcc.RadioItems(
                id="status-radio",
                options=[{"label": "On Time", "value": "on_time"}, {"label": "Delayed", "value": "delayed"}, {"label": "Cancelled", "value": "cancelled"}],
                value=status,
                inline=True,
                style={"marginBottom": "2vh"},
                persistence=True,
                persistence_type="session"
            ),
            html.Label("Completion %:"),
            html.Div([
                dcc.Slider(
                    id="tracker-slider",
                    min=0, max=100, step=1, value=progress,
                    marks={i: f"{i}%" for i in range(0, 101, 20)},
                    tooltip={"placement": "bottom", "always_visible": False},
                    persistence=True,
                    persistence_type="session"
                )
            ], style={"width": "60%", "marginBottom": "2vh"}),
            html.Hr(),
            html.Div([
                html.H4(f"{selected_learner} - Flight Summary", style={"marginBottom": "1vh"}),
                html.Div([
                    html.Span(status_labels[status], style={
                        "background": status_colors[status],
                        "color": "#fff",
                        "borderRadius": "1rem",
                        "padding": "0.3rem 1rem",
                        "marginRight": "1vw",
                        "fontWeight": "bold"
                    }),
                    html.Span(f"Completion: {progress}%", style={"fontWeight": "bold"})
                ]),
                html.Div([
                    html.Div(style={
                        "width": f"{progress}%", "height": "18px", "background": status_colors[status], "borderRadius": "1rem"
                    })
                ], style={"width": "100%", "background": "#eee", "borderRadius": "1rem", "marginTop": "1vh"})
            ], style={"marginTop": "2vh"})
        ], style={"background": "#fff", "borderRadius": "1rem", "boxShadow": "0 2px 8px #e0e0e0", "padding": "2vw", "margin": "auto", "width": "60vw"})
    ])

# Multipage app setup
app = Dash(__name__, suppress_callback_exceptions=True)
app.title = "Multipage Dashboard"
app.layout = html.Div([
    navbar,
    dcc.Location(id="url"),
    html.Div(id="page-content"),
    dcc.Store(id="progress-state", data={
        "learner": "Learner 1",
        "status": "on_time",
        "progress": 30
    }),
    dcc.Store(id="overview-state", data={
        "course": "Route A",
        "mode": "domestic",
        "progress": 50
    })
], style={"minHeight": "100vh", "background": "#e9ecef"})

@app.callback(
    Output("page-content", "children"),
    Input("url", "pathname"),
    Input("progress-state", "data"),
    Input("overview-state", "data")
)
def display_page(pathname, progress_state, overview_state):
    if pathname == "/progress":
        return progress_layout(
            selected_learner=progress_state.get("learner", "Learner 1"),
            status=progress_state.get("status", "on_time"),  # changed fallback to "on_time"
            progress=progress_state.get("progress", 30)
        )
    elif pathname == "/report":
        return report_layout()
    # Overview page
    return overview_layout(
        selected_course=overview_state.get("course", "Course 1"),
        mode=overview_state.get("mode", "self"),
        progress=overview_state.get("progress", 50)
    )

# Callback to update dcc.Store when controls change (only fires on Progress Tracker page)
@app.callback(
    Output("progress-state", "data"),
    Input("learner-dropdown", "value"),
    Input("status-radio", "value"),
    Input("tracker-slider", "value"),
    State("progress-state", "data"),
    prevent_initial_call=True
)
def update_progress_state(learner, status, progress, data):
    data = data or {}
    if learner is not None:
        data["learner"] = learner
    if status is not None:
        data["status"] = status
    if progress is not None:
        data["progress"] = progress
    return data

# Callback to update overview-state
@app.callback(
    Output("overview-state", "data"),
    Input("course-dropdown", "value"),
    Input("mode-radio", "value"),
    Input("progress-slider", "value"),
    State("overview-state", "data"),
    prevent_initial_call=True
)
def update_overview_state(course, mode, progress, data):
    data = data or {}
    if course is not None:
        data["course"] = course
    if mode is not None:
        data["mode"] = mode
    if progress is not None:
        data["progress"] = progress
    return data

if __name__ == "__main__":
    app.run(debug=True, port=5004)
