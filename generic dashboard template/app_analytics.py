# app_analytics.py - Standalone Analytics Dashboard
import dash
from dash import html, dcc, Input, Output, no_update
import plotly.graph_objs as go
import pandas as pd
from datetime import datetime, timedelta

# Sample data for analytics
today = datetime.today()
sample_dates = pd.date_range(today - timedelta(days=30), periods=31).strftime('%Y-%m-%d')
sample_values = [int(50 + 10*i + 10*(-1)**i) for i in range(31)]
sample_categories = ['A', 'B', 'C']
category_data = [100, 150, 80]

# Simple modern navbar
def Navbar():
    return html.Nav([
        html.Div("Analytics Dashboard", style={
            "fontWeight": "bold", "fontSize": "2rem", "color": "#fff"
        })
    ], style={
        "background": "#2d3e50", "padding": "1rem 2rem", "borderRadius": "1rem 1rem 0 0", "marginBottom": "2vh"
    })

# KPI cards
def KPICards():
    return html.Div([
        html.Div([
            html.H4("Total Users", style={"color": "#888"}),
            html.H2("1,234", style={"margin": 0})
        ], className="kpi-card"),
        html.Div([
            html.H4("Revenue", style={"color": "#888"}),
            html.H2("$56,789", style={"margin": 0})
        ], className="kpi-card"),
        html.Div([
            html.H4("Conversion Rate", style={"color": "#888"}),
            html.H2("4.5%", style={"margin": 0})
        ], className="kpi-card"),
    ], style={
        "display": "flex", "gap": "2vw", "marginBottom": "2vh",
        "justifyContent": "center"
    })

# Filters
def Filters():
    return html.Div([
        dcc.DatePickerRange(
            id="date-range",
            start_date=sample_dates[0],
            end_date=sample_dates[-1],
            display_format="YYYY-MM-DD",
            style={"marginRight": "2vw"}
        ),
        dcc.Dropdown(
            id="category-dropdown",
            options=[{"label": c, "value": c} for c in sample_categories],
            value=sample_categories[0],
            clearable=False,
            style={"width": "200px", "marginRight": "2vw"}
        ),
        html.Button("Download Data", id="download-btn", n_clicks=0, style={
            "background": "#2d3e50", "color": "#fff", "border": "none", "borderRadius": "1rem", "padding": "0.5rem 1.5rem", "fontWeight": "bold"
        })
    ], style={"display": "flex", "alignItems": "center", "marginBottom": "2vh", "justifyContent": "center"})

# Line chart for trends
def line_chart_figure(start_date, end_date):
    df = pd.DataFrame({"date": sample_dates, "value": sample_values})
    mask = (df["date"] >= start_date) & (df["date"] <= end_date)
    df = df[mask]
    fig = go.Figure([
        go.Scatter(x=df["date"], y=df["value"], mode="lines+markers", name="Trend", line_shape="spline", marker=dict(size=7, color="#2d3e50"))
    ])
    fig.update_layout(title="Trend Over Time", margin=dict(l=30, r=30, t=40, b=30),
                     paper_bgcolor="#f8fafc", plot_bgcolor="#f8fafc",
                     font=dict(family="Segoe UI, sans-serif", size=14))
    return fig

# Bar chart for categories
def bar_chart_figure(selected_category):
    fig = go.Figure([
        go.Bar(x=sample_categories, y=category_data, marker_color=["#2d3e50" if c == selected_category else "#7FDBFF" for c in sample_categories],
               marker_line_width=0, width=0.5)
    ])
    fig.update_layout(title="Category Breakdown", margin=dict(l=30, r=30, t=40, b=30),
                     paper_bgcolor="#f8fafc", plot_bgcolor="#f8fafc", font=dict(family="Segoe UI, sans-serif", size=14))
    return fig

# App layout
app = dash.Dash(__name__)
app.title = "Analytics Dashboard"

app.layout = html.Div([
    Navbar(),
    html.Div([
        KPICards(),
        Filters(),
        html.Div([
            html.Div([
                dcc.Graph(id="line-chart", figure=line_chart_figure(sample_dates[0], sample_dates[-1]),
                          style={"borderRadius": "1rem", "boxShadow": "0 2px 8px #e0e0e0", "background": "#fff", "padding": "1rem"})
            ], style={"width": "60vw", "display": "inline-block", "verticalAlign": "top"}),
            html.Div([
                dcc.Graph(id="bar-chart", figure=bar_chart_figure(sample_categories[0]),
                          style={"borderRadius": "1rem", "boxShadow": "0 2px 8px #e0e0e0", "background": "#fff", "padding": "1rem"})
            ], style={"width": "30vw", "display": "inline-block", "verticalAlign": "top"}),
        ], style={"display": "flex", "gap": "2vw", "justifyContent": "center"}),
        dcc.Download(id="download-data")
    ], style={"padding": "2vw", "background": "#f8fafc", "borderRadius": "0 0 1rem 1rem", "boxShadow": "0 2px 16px #e0e0e0"})
], style={"minHeight": "100vh", "background": "#e9ecef"})

# Callbacks
@app.callback(
    Output("line-chart", "figure"),
    [Input("date-range", "start_date"), Input("date-range", "end_date")]
)
def update_line_chart(start_date, end_date):
    return line_chart_figure(start_date, end_date)

@app.callback(
    Output("bar-chart", "figure"),
    [Input("category-dropdown", "value")]
)
def update_bar_chart(selected_category):
    return bar_chart_figure(selected_category)

@app.callback(
    Output("download-data", "data"),
    [Input("download-btn", "n_clicks")],
    [Input("date-range", "start_date"), Input("date-range", "end_date")]
)
def download_data(n_clicks, start_date, end_date):
    if n_clicks:
        df = pd.DataFrame({"date": sample_dates, "value": sample_values})
        mask = (df["date"] >= start_date) & (df["date"] <= end_date)
        df = df[mask]
        return dcc.send_data_frame(df.to_csv, "analytics_data.csv")
    return no_update

if __name__ == "__main__":
    app.run(debug=True, port=5000)
